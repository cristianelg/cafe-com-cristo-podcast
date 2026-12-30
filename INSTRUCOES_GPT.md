# Como publicar um dia novo no site Café com Cristo

O site lê tudo deste repositório (branch `main`). Não existe outro passo: o que for gravado aqui aparece no site
(https://grupocafecomcristo.netlify.app e https://cristianelg.github.io/cafe-com-cristo-podcast/) em cerca de 1 a 2 minutos.

## Como o site funciona (importante para os links)
Endereço principal: **https://grupocafecomcristo.netlify.app** (reserva: https://cristianelg.github.io/cafe-com-cristo-podcast/).
O site tem três telas, e uma barra fixa no topo leva de uma para outra (Início, Sobre, Estudo, Playlist e Receber):
1. **Início**: três botões lado a lado, *Sobre*, *Começar o estudo* e *Receber o estudo*.
2. **Sobre**: Grupo de Leitura, propósito e o livro em estudo (o cartão do livro abre o estudo). Não há link de grupo de WhatsApp nem texto sobre amizade ou interação.
3. **Estudo**: um dia de cada vez, com áudios, leitura, estudo bíblico, oração e perguntas.

### Link de cada dia
Cada dia tem o seu próprio link, que abre **direto no estudo daquele dia**, sem passar pela tela inicial:

`https://grupocafecomcristo.netlify.app/#dia-N`   (N = número do dia, sem zero à esquerda)

Exemplos: dia 1 → `https://grupocafecomcristo.netlify.app/#dia-1`; dia 12 → `https://grupocafecomcristo.netlify.app/#dia-12`.
- **Ao enviar o estudo do dia para a Cristiane, sempre incluir o link daquele dia** (não o endereço geral do site).
- O link só funciona depois que o dia estiver publicado em `estudos.json`. Por isso, mande o link **depois** de conferir que o dia está no ar.
- Não é preciso criar nada para o link existir: basta o dia estar em `estudos.json` com o campo `"dia": N`.
- O endereço sem `#dia-N` abre a tela inicial.
## Regras
- Só publicar um dia depois da aprovação da Cristiane para aquela versão.
- **Nunca alterar** `index.html`, `capa-*.webp`, `capa-livro.png` nem a arte de dias já publicados (salvo pedido da Cristiane).
- Nunca apagar dias anteriores de `estudos.json`: apenas **acrescentar** o dia novo no final da lista `estudos`.
- Não publicar o texto do livro (cópia de trechos ou do PDF da autora). Só resumos e estudos próprios.
- O JSON precisa ser válido (aspas duplas, vírgulas, sem comentários). Se falhar, o site mostra erro para todos.

## 1. Estudo do dia: `estudos.json`
Dia N = 27/12/2026 + (N − 1) dias. Dia 40 = 04/02/2027. Copie a estrutura do dia 1 e preencha:

```json
{
  "dia": 2,
  "data": "2026-12-28",
  "titulo": "Título do estudo bíblico",
  "versiculo": "Texto do versículo-base.",
  "referencia": "Livro 0:00",
  "contexto": ["parágrafo", "parágrafo"],
  "aprofundando": ["parágrafo"],
  "complementares": [{"ref": "Salmos 103:1-5", "nota": "tema da passagem"}],
  "aplicacao": ["parágrafo"],
  "leitura": {
    "titulo": "Capítulo / tema da leitura do dia",
    "pdf": "leitura/Cafe_com_Cristo_Dia_02.pdf",
    "resumo": ["parágrafos do resumo da leitura"],
    "versiculos_apoio": [{"ref": "Tiago 1:17", "texto": "..."}],
    "estudo_apoio": [{"titulo": "Subtítulo", "texto": ["parágrafo"]}],
    "leitura_complementar": ["Salmos 100", "Efésios 5:19-20"],
    "perguntas": ["pergunta 1", "pergunta 2", "pergunta 3", "pergunta 4", "pergunta 5"],
    "desafio": {"titulo": "Desafio prático do dia", "itens": ["item 1", "item 2"]}
  },
  "reflexao": "Pergunta para compartilhar do estudo bíblico.",
  "oracao": "Texto da oração do dia, em um parágrafo, terminando com Em nome de Jesus, amém."
}
```
- `leitura.pdf`: preencher **somente** se o PDF do dia for enviado para `leitura/`. Caso contrário, apagar essa linha.
- Campos que não existirem no dia podem ser omitidos; a página só mostra o que estiver preenchido.
- Texto simples: sem Markdown, sem emojis nos campos do site.
- `oracao`: **todo dia tem oração.** É a mesma oração que fecha o `devocional` do roteiro de áudio (`roteiros/dia_NN.json`), com as mesmas palavras, para o texto do site e o áudio dizerem a mesma coisa. Pode ser um texto ou uma lista de parágrafos curtos; termina com "Em nome de Jesus, amém." Linguagem inclusiva, sem Markdown e sem emojis. O site mostra a oração numa seção própria, depois do estudo bíblico.

## 2. Roteiro para os áudios: `roteiros/dia_NN.json` (NN com dois dígitos)
```json
{ "tema": "...", "devocional": "texto falado", "pitada": "texto falado" }
```
Os dois textos começam com **"Olá, queridos!"**, em linguagem inclusiva, sem siglas nem números por extenso difíceis.
O `devocional` termina com a oração do dia (a mesma do campo `oracao` do `estudos.json`), seguida de "Até nosso próximo encontro" e da frase do Café com Cristo.

## 3. Áudios: pasta `audios/`
O site toca automaticamente estes dois arquivos do dia, **com exatamente estes nomes**:

- `audios/Cafe_com_Cristo_Dia_NN_devocional.mp3`
- `audios/Cafe_com_Cristo_Dia_NN_pitada.mp3`

Exemplo do dia 2: `audios/Cafe_com_Cristo_Dia_02_devocional.mp3` e `audios/Cafe_com_Cristo_Dia_02_pitada.mp3`.
Se o arquivo não existir, a página mostra "O áudio deste dia ainda está sendo preparado". Se existir, aparece o player.

Os MP3 são gerados pelo fluxo **Gerar podcasts Café com Cristo** (Actions → Run workflow → informar o dia).
Depois de aprovados, precisam ser copiados para `audios/` com os nomes acima.

## 3.1 Playlist (automática, nada a fazer)
O site tem a aba **Playlist** (https://grupocafecomcristo.netlify.app/#playlist) e o botão "Ouvir todos os áudios" na página inicial. Ela é montada sozinha a partir do `estudos.json` e da pasta `audios/`: todo dia publicado entra nas três listas (completa, devocionais, pitadas) assim que os MP3 existirem. Para isso funcionar:
- Use exatamente os nomes `audios/Cafe_com_Cristo_Dia_NN_devocional.mp3` e `audios/Cafe_com_Cristo_Dia_NN_pitada.mp3`.
- Publique o MP3 **antes** de avisar que o dia está pronto. Arquivo que não existe é simplesmente ignorado.
- Não crie áudios extras, não junte áudios e não copie os MP3 para outras pastas.
## 4. PDF da leitura (opcional): pasta `leitura/`
`leitura/Cafe_com_Cristo_Dia_NN.pdf`, e então preencher `leitura.pdf` no `estudos.json`.

## 5. Arte do dia (imagem): pasta `imagens/`
Cada dia tem **uma imagem própria**, gerada pelo GPT, que o site mostra dentro do estudo, **logo no topo do conteúdo do dia, do lado esquerdo** (depois do título e do menu, antes do versículo), com o áudio e o texto ao lado. O banner "Café com Cristo" no topo do estudo continua igual em todos os dias; a arte do dia é uma segunda imagem, só do dia.

**Onde salvar** (no repositório, branch `main`):

`imagens/Cafe_com_Cristo_Dia_NN.webp`   (NN com dois dígitos)

Exemplos: `imagens/Cafe_com_Cristo_Dia_02.webp`, `imagens/Cafe_com_Cristo_Dia_15.webp`.
- Aceitos também, com o mesmo nome: `.jpg`, `.jpeg` ou `.png`. Preferir `.webp` (menor e mais rápido no celular).
- Se a imagem do dia não existir, simplesmente não aparece nada. Nada quebra.
- Tamanho recomendado: quadrada ou levemente vertical (cerca de 1200 × 1300 px), até 400 KB.
- A imagem já aparece sozinha: **não é preciso** alterar o `estudos.json` (só use o campo opcional `"imagem": "imagens/outro_nome.webp"` se o nome for diferente do padrão).

**Como gerar** (mesmo padrão da arte do dia 1, que está em `imagens/Cafe_com_Cristo_Dia_01.webp`):
- Estilo delicado e acolhedor: tons de creme, rosa e bordô, luz suave, xícara de café, flores e a Bíblia aberta.
- Sempre com a **capa do livro Gratidão** (Mary K. Mohler) à esquerda.
- Topo à direita: marca "Café com Cristo" + faixa "Grupo de Estudo" + "40 Dias de Gratidão com Cristo".
- Quadro "DIA NN/40" com "Tema de Hoje:" e o **tema do dia** em destaque.
- Rodapé em faixa bordô com o **versículo do dia** e a referência (a mesma de `estudos.json`).
- Todo texto da imagem em português, sem erros de ortografia; conferir antes de salvar.
- Não usar rostos de pessoas reais.

**Ordem**: gerar a arte junto com o estudo, mostrar à Cristiane **na aprovação do dia**, e só depois de aprovada gravar em `imagens/` (como o resto do conteúdo).
## Ordem recomendada para cada dia
1. Gravar `roteiros/dia_NN.json` → o fluxo gera os dois MP3 (artefato privado de revisão).
2. Cristiane aprova texto e áudio.
3. Copiar os MP3 aprovados para `audios/` e a arte aprovada para `imagens/`.
4. Acrescentar o dia em `estudos.json` (se o PDF existir, enviá-lo antes e preencher `leitura.pdf`).
5. Conferir no site se o dia apareceu com os dois players e a oração.
6. Enviar à Cristiane o estudo do dia com o **link do dia** (`https://grupocafecomcristo.netlify.app/#dia-N`).
