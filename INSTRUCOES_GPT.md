# Como publicar um dia novo no site Café com Cristo

O site lê tudo deste repositório (branch `main`). Não existe outro passo: o que for gravado aqui aparece no site
(https://cristianelg.github.io/cafe-com-cristo-podcast/ e no endereço do Netlify) em cerca de 1 a 2 minutos.

## Regras
- Só publicar um dia depois da aprovação da Cristiane para aquela versão.
- **Nunca alterar** `index.html`, `capa-*.webp`, `capa-livro.png`.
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

## 4. PDF da leitura (opcional): pasta `leitura/`
`leitura/Cafe_com_Cristo_Dia_NN.pdf`, e então preencher `leitura.pdf` no `estudos.json`.

## Ordem recomendada para cada dia
1. Gravar `roteiros/dia_NN.json` → o fluxo gera os dois MP3 (artefato privado de revisão).
2. Cristiane aprova texto e áudio.
3. Copiar os MP3 aprovados para `audios/`.
4. Acrescentar o dia em `estudos.json` (se o PDF existir, enviá-lo antes e preencher `leitura.pdf`).
5. Conferir no site se o dia apareceu com os dois players.
