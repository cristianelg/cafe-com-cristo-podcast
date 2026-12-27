# Café com Cristo — Fábrica de podcasts (protótipo 1)
Gera dois arquivos MP3 por dia: devocional e Uma Pitada de Estudo Bíblico.
Trilha instrumental original (gerada para este projeto), reutilizada com transições suaves.
Abertura 5 s, encerramento 7 s, narração em primeiro plano.

## Primeiro teste
Instale Python 3.10+ e FFmpeg (incluindo ffprobe no PATH).
No terminal, dentro da pasta do projeto:
```
python -m pip install -r requirements.txt
python gerar.py --dia 1
```
O Edge TTS é um cliente não oficial de um serviço online; não tem cobrança direta pelo pacote, mas disponibilidade, termos de uso e limites do serviço podem mudar. O teste de voz neste ambiente falhou por certificado/conexão. Não desative a verificação TLS.
Para o Piper offline, instale piper-tts e obtenha um modelo de voz pt-BR de licença adequada (.onnx e .onnx.json), previamente escolhido e testado. Não está incluído:
```
python -m pip install piper-tts
python gerar.py --dia 1 --engine piper --model /caminho/voz.onnx
```
Para usar uma gravação autorizada:
```
python gerar.py --dia 1 --tipo devocional --voz-gravada minha_voz.wav
```
A narração é preservada. Ajuste o volume da trilha com --gain 0.10 ou a voz Edge com --voice e --rate=-8%.
Arquivos de saída ficam em saida/. O programa não sobrescreve áudios existentes.
## Automatizar
Inclua um JSON em roteiros/dia_02.json etc. seguindo o exemplo do dia 1. O conteúdo é preparado e revisado separadamente, sem precisar de API do ChatGPT. Só o dia 1 está incluído.
No repositório privado, abra Actions e execute manualmente. O primeiro envio do workflow aciona um teste do dia 1. Valide a voz e os dois arquivos antes de habilitar agendamento (descomente schedule). O dia é determinado pelo calendário de São Paulo; início 27/12/2026. Final 04/02/2027. O agendamento é exemplo de 07h00, modificável; GitHub Actions pode atrasar e tem franquias/termos aplicáveis. Após executar, baixe os MP3 nos Artifacts; não há envio automático ao WhatsApp ou Drive. Se faltar roteiro, o processo para explicitamente. O agendamento diário está desativado até validar a narração e preparar os roteiros restantes.

## Validação desta versão
- Instalação de Edge TTS e Piper concluída neste ambiente.
- Edge: tentativa de narrar uma frase em português chegou à conexão, mas falhou na verificação do certificado TLS; não foi produzido áudio de voz.
- Piper: instalação e comando de ajuda verificados, sem modelo feminino disponível localmente.
- Mixagem Python/FFmpeg: teste técnico com tom de 58 segundos (não é uma voz) e trilha original de 48 segundos, gerando MP3 de 70 segundos com repetição suave, entrada e saída. Decodificação aprovada, sem estouro detectado na medição.
- Trilha original: decodificação e duração verificadas; qualidade musical não foi avaliada por escuta neste ambiente.
