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
## Rotina diária e aprovação editorial
- Dia 1: 27/12/2026; dia 40: 04/02/2027 (horário de Brasília).
- Um roteiro JSON por dia em `roteiros/dia_XX.json`, com tema, devocional e pitada. Ambos iniciam com **Olá, queridos!**, e usam linguagem inclusiva.
- Alterar ou criar um roteiro em main aciona a geração de MP3 daquele dia, sem publicar no site. Também é possível executar manualmente em Actions.
- Os dois MP3 são mantidos como artefato privado por 7 dias. A automação diária deve enviá-los para Cristiane por e-mail, com o texto do estudo e links privados quando necessário.
- Pendente de aprovação: todo conteúdo novo é rascunho. Só publicar no site depois de aprovação explícita de Cristiane para a versão e o dia correspondentes. Não copiar automaticamente para audios/ nem expor a chave ou token do GitHub em código cliente.
- O agendamento de preparação fica na automação ChatGPT, não no cron do GitHub Actions. Se houver erro ou risco de cobrança, avisar Cristiane; não contratar serviços pagos.

## Validação desta versão
- Instalação de Edge TTS e Piper concluída neste ambiente.
- Edge: tentativa de narrar uma frase em português chegou à conexão, mas falhou na verificação do certificado TLS; não foi produzido áudio de voz.
- Piper: instalação e comando de ajuda verificados, sem modelo feminino disponível localmente.
- Mixagem Python/FFmpeg: teste técnico com tom de 58 segundos (não é uma voz) e trilha original de 48 segundos, gerando MP3 de 70 segundos com repetição suave, entrada e saída. Decodificação aprovada, sem estouro detectado na medição.
- Trilha original: decodificação e duração verificadas; qualidade musical não foi avaliada por escuta neste ambiente.
