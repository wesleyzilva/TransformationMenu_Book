# Revisão cruzada, um dia por vez

*Começada em 06/12/2026. O objetivo: que cada dia do livro fique de pé sozinho, para o leitor que lê só o Cardápio, o Prólogo, aquele dia e a Conclusão. É a promessa que o Cardápio faz na primeira página.*

---

## As cinco peças

Toda rodada revisa as mesmas quatro peças fixas e um dia:

1. **Cardápio** (`capitulos/00-cardapio.md`), o sumário
2. **Prólogo e Introdução** (`capitulos/00-prologo-e-introducao.md`)
3. **O dia:** o capítulo e o apêndice que vem depois dele (no Sábado, também a ficha extra do jejum; na Quinta, também a ficha extra "Cuide da Cabeça")
4. **Conclusão** (`capitulos/08-conclusao-e-finais.md`), com "O Caminho" e as listas
5. **Pós-Conclusão** (`capitulos/08c-pos-conclusao-iai-chef.md`), o pedido que dá começo à IAí Chef. Entrou em 08/12/2026, a pedido do autor, porque a IAí Chef é usada em cada capítulo

As peças fixas mudam a cada rodada (é para isso que a rodada existe). Por isso o pacote seguinte só se monta depois que a rodada anterior voltou e foi aplicada.

---

## Uma rodada, passo a passo

0. **Preparar o dia (o Claude faz).** O apêndice do dia passa para o modelo da ficha técnica, como o piloto da Sexta (`capitulos/03b-apendice-3-proposito.md`): na ficha, para que serve, a metodologia, a ferramenta, o ritual (quando houver), a pedra do caminho explicada, no caderno, ligação e ponte. E o capítulo passa a nomear a metodologia e a ferramenta em língua de cozinha. Regra do autor (06/12/2026): todo dia tem metodologia e ferramenta.
1. **Montar o pacote.** No terminal, na pasta do repositório:
   `python revisao\montar-pacote.py sexta`
   O script cria `revisao\rodada-01-sexta\` com as cinco peças em texto (`1-cardapio.txt`, `2-prologo-e-introducao.txt`, `3-sexta.txt`, `4-conclusao.txt`, `5-pos-conclusao.txt`), sem as notas para o autor, e o `COLAR-NA-IA.txt`, o prompt já preenchido para o dia.
2. **Revisar fora.** Abra a IA revisora, suba as cinco peças como fontes e cole o conteúdo do `COLAR-NA-IA.txt`.
3. **Trazer a resposta.** Copie a tabela que a IA devolver e cole na conversa com o Claude, ou salve como `RESPOSTA.md` na pasta da rodada.
4. **Aplicar e registrar.** O Claude confere cada achado no texto, aplica o que for aceito nas cinco peças, anota em `VOLTA.md` (na pasta da rodada) o que foi aceito, o que foi recusado e por quê, e registra a decisão em `docs/guia-do-autor.md`, seção 11.
5. **Só então a próxima.** Uma rodada por vez.

Se a pasta da rodada já tiver `RESPOSTA.md`, o script não a sobrescreve: as peças são a foto do que foi revisado.

---

## Qual IA

**Principal: NotebookLM** (Google). Ele responde só a partir das fontes que você sobe, e cada afirmação vem com o link para o trecho de onde saiu. Numa revisão cruzada isso é o que mais importa: quando ele disser "o Prólogo promete X e a Sexta não entrega", você clica e confere na hora. Suba cada `.txt` como uma fonte separada, para a citação dizer de qual peça veio.

**Segunda opinião (opcional): ChatGPT ou Gemini**, com o modelo de raciocínio do seu plano, para a leitura de tom e de fé. O mesmo `COLAR-NA-IA.txt` funciona nos três; nesses dois, anexe os cinco arquivos à mensagem.

**Por que não o Claude:** o livro foi coescrito com o Claude. Uma IA de outra família não divide os mesmos pontos cegos, nem a mesma simpatia pelo próprio estilo. O Claude entra na volta, para aplicar o que você aceitar sem perder a sua voz.

**Antes de subir o livro inédito:** confira nas configurações da ferramenta a opção de não usar os seus dados para treinar o modelo.

---

## A ordem das rodadas (o ciclo, a partir da Sexta)

| Rodada | Dia | Peça 3 | Estado |
|---|---|---|---|
| 01 | Sexta | `03` + `03b` (piloto da ficha técnica) | montada, aguardando a resposta da IA revisora |
| 02 | Sábado | `04` + `04b` + `04c` (o jejum) | — |
| 03 | Domingo | `05` + `05b` | — |
| 04 | Segunda | `06` + `06b` | — |
| 05 | Terça | `07` + `07b` | — |
| 06 | Quarta | `01` + `01b` | — |
| 07 | Quinta | `02` + `02b` + `02c` (a ficha extra, Cuide da Cabeça) | — |

---

## Regras

- **Uma rodada por vez.** A próxima só começa com a anterior aplicada e registrada.
- **A IA revisora não reescreve.** Ela aponta e sugere, no máximo duas frases por sugestão. Quem decide é o autor; quem aplica, preservando a voz de cada dia, é o Claude.
- **O que muda nas peças fixas vale para todas as rodadas seguintes.** Se a Sexta pedir uma linha nova no Prólogo, o Domingo vai ser revisado já com ela.
- **`[PREENCHER]` e cenas reconstruídas não são erro.** O prompt avisa a IA revisora.
- **A revisora também confere a regra do autor:** todo dia com metodologia e ferramenta, a pedra dita no capítulo e explorada no apêndice (item 2 do prompt).
- **O prompt é um só** (`revisao/PROMPT-REVISAO.md`). Se você mudar o prompt, mude ali, e as rodadas seguintes saem com a versão nova.
