# Café com Cristo — Fábrica de podcasts (narração didática e pausada)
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
A narração é preservada. Ajuste o volume da trilha com --gain 0.10 ou a voz Edge com --voice e --rate=-18%.
Arquivos de saída ficam em saida/. O programa preserva os arquivos existentes por padrão; use `--force` para regenerar com substituição atômica após validação.
## Rotina diária: publicação automática
- Dia 1: 27/12/2026; dia 40: 04/02/2027 (horário de Brasília).
- Cristiane autorizou em 27/12/2026 a publicação automática diária de roteiros autorais, estudos autorais e MP3 originais no repositório público, sem aprovação prévia.
- Um roteiro por dia em `roteiros/dia_NN.json`, com tema, devocional e pitada. Os dois iniciam com "Olá, queridos!".
- Criação/alteração do roteiro em main dispara o workflow, que gera ambos os MP3, verifica o par, decodifica os arquivos, e publica apenas em `audios/`. O artefato da mesma execução permanece disponível por 7 dias.
- Após os MP3 aparecerem no repositório, a automação diária confirma a validade de `estudos.json`, preserva todos os registros anteriores, e acrescenta somente o dia novo. O site lê essa lista e os áudios. Nenhuma alteração em index.html, capa-*.webp, capa-livro.png ou layout.
- WhatsApp é o canal principal: às 19h da véspera, horário de Brasília, envie um único e-mail a Cristiane com mensagem pronta para copiar, um MP3 combinado (mensagem, estudo e oração), uma arte e o PDF autoral do estudo diário. Valide todos os componentes antes do envio. O PDF autoral deve ser o mesmo arquivo publicado no site, no padrão do Dia 03, indicando capítulo e páginas físicas previstas, sem copiar texto, reproduzir páginas ou publicar o PDF privado original do livro. É material autoral de apoio, não substituto da leitura. Cristiane autorizou expressamente a publicação automática dos PDFs autorais de todos os Dias 1 a 40. Salve em `leitura/Cafe_com_Cristo_Dia_NN.pdf`, confirme o arquivo no repositório e somente então vincule `leitura.pdf` no registro do dia em `estudos.json`; confira o botão de download no site oficial. Em falha persistente, preserve os materiais, omita o campo até recuperação e informe no ChatGPT.
- Site oficial: https://grupocafecomcristo.netlify.app/. A última linha da mensagem pronta para WhatsApp é sempre o link específico e validado `https://grupocafecomcristo.netlify.app/#dia-N` (N sem zero à esquerda); `https://cristianelg.github.io/cafe-com-cristo-podcast/#dia-N` é somente reserva se o principal estiver indisponível.
- Antes de enviar, confira a caixa Enviados para impedir duplicidade. Use um só provedor por envio confirmado, sem enviar segundo e-mail ou complemento automático. Se houver falha, tente recuperar antes do envio e informe pendências no ChatGPT; não marque pacote incompleto como completo.
- Agenda diária no ChatGPT; não habilitar um segundo cron. Se houver falha, informar Cristiane; não contratar serviços pagos.
 
## Recovery — recuperação sem duplicar ou perder estudos
1. Consulte Actions → Gerar podcasts Café com Cristo e o estado de `roteiros/dia_NN.json`, dos dois arquivos em `audios/` e de `estudos.json`.
2. Se a geração falhar, use Re-run failed jobs na execução existente ou Run workflow com o número do dia; o job gera os dois arquivos e publica o par após validação. Não há necessidade de recriar o roteiro se estiver correto.
3. Se os dois MP3 já estiverem presentes, mas o estudo ainda não, valide-os e apenas acrescente o registro daquele dia ao JSON atual. Nunca repita o dia existente. Se só o e-mail faltou e nenhum e-mail do dia foi entregue, envie o pacote único após validação; se já foi entregue, não reenvie nem complemente automaticamente.
4. Se um estudo publicado tiver um erro, preserve todos os outros estudos. Corrija exclusivamente aquele registro e valide o JSON. Para desfazer uma publicação com problema, use a versão/commit registrado e faça um novo commit corretivo apenas no conteúdo daquele dia, sem reset global ou force push. Uma reversão do commit completo só deve ser usada se não desfizer mudanças posteriores independentes.
5. Confirme novamente o site e os players. Se uma etapa estiver indisponível, preserve o material, tente recuperação e relate o erro no ChatGPT. Verifique o endereço de reserva se o principal estiver indisponível; não envie link não verificado.
 
### Checkpoint de demonstração Dia 02 (28/12/2026)
- Workflow de publicação: `09ea673b501220fd0ad9a83da36f209e720ed13d`
- Roteiro: `3613cd2dbc76260167b2d2dec0a4466d22fea617`
- Execução Actions: [52124775296](https://github.com/cristianelg/cafe-com-cristo-podcast/actions/runs/52124775296)
- MP3 publicados: `df9d7aca17207abc64b2d55e7f732181516eb517`
- Estudo: `5bf0548ea00cd4c551e6b4cdd7684b19a39c1c15` (Dia 1 preservado).
- Blob de estudos.json imediatamente antes do Dia 2: `23a17d61fda8ab397ad6db809ce5644b86180d6e`.
- Ambos os MP3 foram decodificados e comparados com os blobs publicados. O Dia 2 apareceu no site com os dois players.

## Validação desta versão
- Instalação de Edge TTS e Piper concluída neste ambiente.
- Edge: tentativa de narrar uma frase em português chegou à conexão, mas falhou na verificação do certificado TLS; não foi produzido áudio de voz.
- Piper: instalação e comando de ajuda verificados, sem modelo feminino disponível localmente.
- Mixagem Python/FFmpeg: teste técnico com tom de 58 segundos (não é uma voz) e trilha original de 48 segundos, gerando MP3 de 70 segundos com repetição suave, entrada e saída. Decodificação aprovada, sem estouro detectado na medição.
- Trilha original: decodificação e duração verificadas; qualidade musical não foi avaliada por escuta neste ambiente.

## Perfil narrativo
- Edge TTS: `pt-BR-FranciscaNeural` a -18%; Piper: `atempo=0.90` (configuração anterior restaurada por solicitação de Cristiane em 28/12/2026). Configuração aplicável aos próximos dias; preservar os MP3 dos dias 1 e 2 já publicados.
- Roteiros aceitam listas de objetos `texto` e `pausa` (em segundos); texto antigo continua aceito.
- Pausas de cerca de 1,4–2 s entre blocos e 3,5 s em perguntas reflexivas.
- Trilha de fundo em 0,07 de ganho durante a fala; introdução de 5 s e encerramento de 7 s.
- Estruture os próximos roteiros com contexto, explicação, exemplo, aplicação, reflexão e oração. Não acrescente texto não autorizado do livro.

### Dia 03 — PDF autoral e correção de áudio
- Cristiane autorizou expressamente a publicação do PDF autoral do estudo Dia 03 em 28/12/2026, sem reprodução das páginas do livro. O arquivo autorizado foi publicado em `leitura/Cafe_com_Cristo_Dia_03.pdf`, vinculado a `estudos.json`; Cristiane posteriormente estendeu a autorização aos PDFs autorais de todos os Dias 1 a 40, sem aprovação adicional.
- Regenerar exclusivamente as faixas do Dia 03 no ritmo restaurado (-18%). Preserve os áudios dos Dias 1 e 2.

### Padronização dos PDFs autorais — 29/12/2026
- Por solicitação de Cristiane, substituir os PDFs dos Dias 1 e 2 por estudos autorais com a mesma identidade visual do Dia 03; manter o PDF autoral do Dia 03 e todos os textos, orações, imagens e áudios publicados. Não publicar recortes ou páginas originais do livro, inclusive nos dias futuros. O livro integral permanece separado, na Library, para download privado por Cristiane; não anexar o livro integral nem trechos originais ao e-mail diário. O PDF autoral de estudo integra o pacote único e fica disponível pelo link do estudo. Gerar e publicar os próximos PDFs dia a dia no mesmo padrão, conforme planejamento.json, sem antecipar estudos não validados.
