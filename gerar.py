"""Fábrica de podcasts: Python 3.10+, FFmpeg e Edge TTS ou Piper."""
import argparse
import asyncio
import json
import re
import os
import shutil
import subprocess
import tempfile
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent

def run(*args, timeout=180):
    return subprocess.run([str(a) for a in args], check=True, capture_output=True,
                          text=True, stdin=subprocess.DEVNULL, timeout=timeout).stdout

def duration(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "default=noprint_wrappers=1:nokey=1", path).strip())

async def edge(text, path, voice, rate):
    import edge_tts
    await asyncio.wait_for(edge_tts.Communicate(text, voice, rate=rate).save(str(path)), 120)

def narrate(text, path, args):
    if args.engine == "edge":
        asyncio.run(edge(text, path, args.voice, args.rate))
    else:
        if not args.model or not Path(args.model).is_file():
            raise ValueError("Informe --model com um modelo Piper local .onnx e seu .onnx.json.")
        import sys
        subprocess.run([sys.executable, "-m", "piper", "-m", args.model, "-f", str(path)],
                       input=text, text=True, check=True, timeout=180)
    if not path.exists() or duration(path) <= 0:
        raise ValueError("A síntese não retornou áudio válido.")

def sections(content):
    """Accept legacy string or a list of {texto, pausa} blocks."""
    if isinstance(content, str):
        blocks = []
        for paragraph in re.split(r"\n\s*\n", content):
            sentences = re.split(r"(?<=[.!?])\s+", paragraph.strip())
            group = []
            for sentence in sentences:
                if not sentence:
                    continue
                if group and len(" ".join(group + [sentence]).split()) > 65:
                    blocks.append({"texto": " ".join(group), "pausa": 1.4})
                    group = []
                group.append(sentence)
                if sentence.endswith("?"):
                    blocks.append({"texto": " ".join(group), "pausa": 3.5})
                    group = []
            if group:
                blocks.append({"texto": " ".join(group), "pausa": 1.4})
        return blocks
    if not isinstance(content, list) or not content:
        raise ValueError("Forneça texto ou lista de blocos narrativos.")
    blocks = []
    for block in content:
        if not isinstance(block, dict) or not isinstance(block.get("texto"), str):
            raise ValueError("Cada bloco precisa de texto.")
        text = block["texto"].strip()
        pause = float(block.get("pausa", 1.4))
        if not text or not 0 <= pause <= 8:
            raise ValueError("Bloco vazio ou pausa fora do intervalo 0–8 s.")
        blocks.append({"texto": text, "pausa": pause})
    return blocks

def narrate_sections(content, path, args):
    """Renderiza cada bloco separadamente; pausas são inseridas na faixa de voz."""
    blocks = sections(content)
    if not blocks:
        raise ValueError("Roteiro sem blocos válidos.")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        files = []
        for i, block in enumerate(blocks):
            raw = tmp / f"voz-{i:03d}.{ 'mp3' if args.engine == 'edge' else 'wav' }"
            narrate(block["texto"], raw, args)
            pcm = tmp / f"bloco-{i:03d}.wav"
            tempo = "atempo=0.90," if args.engine == "piper" else ""
            run("ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                f"{tempo}aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={block['pausa']}",
                "-c:a", "pcm_s16le", pcm)
            files.append(pcm)
        manifest = tmp / "concat.txt"
        manifest.write_text("".join(f"file '{p.name}'\n" for p in files), encoding="utf-8")
        run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
            "-i", manifest, "-c:a", "pcm_s16le", path)

def mix(voice, music, dest, gain=0.07):
    n = duration(voice)
    intro, outro = 5, 7
    total = n + intro + outro
    # Prepara uma trilha que se repete com transições suaves de 1 segundo.
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        bed = tmp / "bed.wav"
        length = duration(music)
        if length < 4:
            raise ValueError("A trilha deve ter pelo menos 4 segundos.")
        run("ffmpeg", "-v", "error", "-y", "-i", music, "-ar", "44100", "-ac", "2", bed)
        while duration(bed) < total:
            joined = tmp / "joined.wav"
            run("ffmpeg", "-v", "error", "-y", "-i", bed, "-i", bed,
                "-filter_complex", "acrossfade=d=1:c1=tri:c2=tri", joined)
            joined.replace(bed)
        start_outro = intro + n
        volume = f"if(lt(t,3),0.28,if(lt(t,5),0.28-(t-3)*(0.28-{gain})/2,if(lt(t,{start_outro}),{gain},min(0.28,{gain}+(t-{start_outro})*(0.28-{gain})/2))))"
        graph = (f"[0:a]aresample=44100,aformat=channel_layouts=stereo,"
                 f"loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,adelay=5000:all=1,apad=pad_dur={outro}[v];"
                 f"[1:a]atrim=duration={total},volume='{volume}':eval=frame,"
                 f"afade=t=in:d=1,afade=t=out:st={total-4}:d=4[m];"
                 "[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[out]")
        temporary = tmp / "resultado.mp3"
        run("ffmpeg", "-v", "error", "-y", "-i", voice, "-i", bed, "-filter_complex", graph,
            "-map", "[out]", "-t", str(total), "-c:a", "libmp3lame", "-b:a", "128k", temporary)
        run("ffmpeg", "-v", "error", "-i", temporary, "-f", "null", "-")
        if abs(duration(temporary)-total) > 0.5:
            raise ValueError("Duração inesperada na mixagem.")
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Publicação atômica: nunca substitui o anterior por arquivo incompleto.
        staged = dest.with_suffix(".pending.mp3")
        try:
            shutil.copyfile(temporary, staged)
            os.replace(staged, dest)
        finally:
            staged.unlink(missing_ok=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dia", type=int, help="Dia de 1 a 40; padrão: calendário de São Paulo.")
    parser.add_argument("--inicio", default="2026-12-27")
    parser.add_argument("--engine", choices=["edge", "piper"], default="edge")
    parser.add_argument("--voice", default="pt-BR-FranciscaNeural")
    parser.add_argument("--rate", default="-18%")
    parser.add_argument("--model", help="Arquivo .onnx Piper para execução local.")
    parser.add_argument("--music", type=Path, default=ROOT/"assets"/"trilha_original.mp3")
    parser.add_argument("--gain", type=float, default=.07)
    parser.add_argument("--output", type=Path, default=ROOT/"saida")
    parser.add_argument("--tipo", choices=["devocional","pitada","ambos"], default="ambos")
    parser.add_argument("--force", action="store_true", help="Regenera e substitui o MP3 somente após validação.")
    parser.add_argument("--voz-gravada", type=Path, help="Usa gravação em vez de síntese. Requer --tipo devocional ou pitada.")
    args = parser.parse_args()
    if not 0 <= args.gain <= .28:
        parser.error("--gain deve estar entre 0 e 0.28")
    if args.voz_gravada and args.tipo=="ambos":
        parser.error("Escolha um tipo para a gravação.")
    day = args.dia if args.dia is not None else (datetime.now(ZoneInfo("America/Sao_Paulo")).date()-date.fromisoformat(args.inicio)).days+1
    if not 1 <= day <= 40:
        parser.error("Data fora dos 40 dias. Escolha --dia entre 1 e 40.")
    for tool in ("ffmpeg","ffprobe"):
        if not shutil.which(tool): parser.error(f"Instale {tool}.")
    if not args.music.is_file(): parser.error("Trilha não encontrada.")
    if args.voz_gravada and not args.voz_gravada.is_file(): parser.error("Gravação não encontrada.")
    source = ROOT/"roteiros"/f"dia_{day:02d}.json"
    if not source.exists() and not args.voz_gravada:
        parser.error(f"Roteiro ausente: {source.name}. Adicione o conteúdo aprovado antes de gerar.")
    lesson = json.loads(source.read_text(encoding="utf-8")) if source.exists() else {}
    kinds = ["devocional","pitada"] if args.tipo=="ambos" else [args.tipo]
    for kind in kinds:
        dest = args.output/f"Cafe_com_Cristo_Dia_{day:02d}_{kind}.mp3"
        if dest.exists() and not args.force:
            print(f"Já existe: {dest}. Use --force para regenerar.")
            continue
        with tempfile.TemporaryDirectory() as tmp:
            voice = args.voz_gravada
            if voice is None:
                voice = Path(tmp)/"voz.wav"
                content = lesson.get(kind,"")
                if not content: parser.error(f"Roteiro vazio: {kind}")
                narrate_sections(content,voice,args)
            mix(voice,args.music,dest,args.gain)
        print(f"Pronto: {dest} ({duration(dest):.1f}s)")
if __name__=="__main__":
    try: main()
    except Exception as e:
        raise SystemExit(f"Falha na geração: {e}") from e
