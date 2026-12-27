"""Gera o áudio (mp3) de cada estudo de estudos.json que ainda não tem áudio.

Uso:
    pip install edge-tts
    python gerar_audios.py
"""
import asyncio
import json
from pathlib import Path

import edge_tts

PASTA = Path(__file__).parent
ARQ = PASTA / "estudos.json"
VOZ = "pt-BR-FranciscaNeural"  # voz feminina; para masculina: pt-BR-AntonioNeural


def montar_fala(e: dict) -> str:
    partes = [f"Dia {e['dia']}. {e['titulo']}."]
    if e.get("versiculo"):
        partes.append(f"{e['versiculo']} {e.get('referencia', '')}.")
    partes += e.get("contexto", [])
    partes += e.get("aprofundando", [])
    for c in e.get("complementares", []):
        partes.append(f"Leia também {c['ref']}: {c['nota']}.")
    partes += e.get("aplicacao", [])
    if e.get("reflexao"):
        partes.append("Para compartilhar. " + e["reflexao"])
    return "\n\n".join(partes)


async def main():
    dados = json.loads(ARQ.read_text(encoding="utf-8"))
    (PASTA / "audios").mkdir(exist_ok=True)
    mudou = False
    for e in dados["estudos"]:
        destino = f"audios/dia-{int(e['dia']):02d}.mp3"
        if e.get("audio") and (PASTA / e["audio"]).exists():
            continue
        print("Gerando", destino)
        await edge_tts.Communicate(montar_fala(e), VOZ).save(str(PASTA / destino))
        e["audio"] = destino
        mudou = True
    if mudou:
        ARQ.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Pronto.")


asyncio.run(main())
