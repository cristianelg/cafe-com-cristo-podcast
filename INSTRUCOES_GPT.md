# Como publicar o estudo do dia

O site lê o arquivo `estudos.json` deste repositório. Para publicar um dia novo:

1. Abra `estudos.json` e **acrescente um item no final da lista `estudos`**, sem apagar os anteriores.
2. Use exatamente os campos do Dia 1 como modelo:
   `dia`, `data` (AAAA-MM-DD), `titulo`, `versiculo`, `referencia`, `contexto` (lista de parágrafos),
   `aprofundando` (lista), `complementares` (lista de `{ref, nota}`), `aplicacao` (lista),
   `leitura` (resumo, versículos de apoio, estudo de apoio, leitura complementar, perguntas),
   `reflexao` (texto) e `audio` (caminho, ex.: `audios/dia-02.mp3`; deixe `""` se ainda não houver).
3. Se houver áudio, envie o mp3 para a pasta `audios/` com o nome `dia-NN.mp3` (dois dígitos).
4. Faça o commit na branch `main`. A página mostra o estudo na data indicada em `data`.

Não altere `index.html`.
