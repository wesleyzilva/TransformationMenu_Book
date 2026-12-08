<!--
08/12/2026, "SIM, CHEF!" (você pediu para brincar com o termo): SUGESTÃO MINHA de onde ele entra aqui. A IAí Chef responde "Sim, Chef!" quando a pessoa confirma o plano (passo 3 do prompt), a seção "A IA é o ajudante" explica por quê (o Chef é o leitor) e a lista "Por que cada parte está ali" ganhou uma linha. Se preferir a IAí Chef sem isso, eu tiro os três.
PÓS-CONCLUSÃO. STATUS: RASCUNHO EM 06/12/2026, a pedido do autor. Desde 08/12/2026 está no Cardápio (bloco "Para Viagem") e é a quinta peça de todo pacote de revisão, porque a IAí Chef é usada em cada capítulo.
- Lugar sugerido: entre "A Sua Cozinha" e "Sobre o Autor", dentro de 08-conclusao-e-finais.md. Se preferir arquivo próprio, o nome 08c segue o padrão do jejum (04c).
- Frase da IAí Chef, como você pediu: "Chamado: todo mundo é desenvolvedor. Então desenvolva-se." A pontuação é minha. Se a intenção for "todo mundo foi chamado a ser desenvolvedor", me diga. Se a frase soar a coach, e o livro pede o contrário, uma alternativa de cozinha: "Todo mundo é desenvolvedor da própria cozinha. Então cozinhe."
- Identidade da IAí Chef: o Prólogo e a Sobre o Autor dizem que ela "não dá respostas; faz as perguntas certas". No prompt, ela pergunta antes e monta só com o que a pessoa disse. Não inventa prazo nem responsável.
- [PREENCHER] da abertura: a sua primeira vez pedindo algo a uma IA. Se não quiser contar, apague o parágrafo.
- Provérbios 16:9: confira na ARA antes de publicar (regra do plano, G2).
- Os blocos JSON foram validados com Python.
- A IAí Chef segue em construção, como diz o Prólogo. O texto não promete o app.
-->

# Pós-Conclusão

## O pedido certo: como pedir um plano que você consegue ver

A conclusão fecha a conversa. A cozinha, não. Depois que o último prato sai, sobra a mesa, sobra a louça e sobra a pergunta que quase todo mundo faz na segunda-feira: *e agora, por onde eu começo?*

[PREENCHER: a sua primeira vez pedindo algo a uma inteligência artificial, em uma frase. Se não quiser contar, apague este parágrafo.]

Eu tenho uma resposta pequena, e ela cabe numa receita. Nesta Pós-Conclusão você aprende a pedir a uma IA um plano que vira uma página visual: um quadro com o que está na despensa, o que está no fogão e o que já foi servido. Nada de mágica. Um pedido bem escrito, um pouco de organização e um arquivo que abre no navegador.

Antes da receita, o vocabulário, sem jargão:

- **Prompt** é o pedido escrito para a IA. É a receita escrita: diz o que fazer, com quais ingredientes e em que forma o prato deve sair.
- **JSON** é uma ficha de ingredientes escrita de um jeito que o computador lê. Cada coisa tem um nome (a chave) e um conteúdo (o valor), e as coisas se agrupam em listas, como pratos numa mesa.
- **HTML** é a página que o navegador abre. É o prato servido.

Juntando: o prompt pede, o JSON organiza os ingredientes do plano, e o HTML mostra o prato pronto.

## Panela velha é que faz comida boa

Tem um ditado brasileiro que diz exatamente isso. Ele não fala de ferramenta. Fala de conhecer a panela: saber onde ela queima, qual boca do fogão esquenta mais, quanto tempo ela aguenta. Com a IA é igual. Você não precisa de ferramenta nova nem de curso. Precisa de clareza sobre o que quer, e isso dá para escrever em cinco linhas.

## O pedido é a receita escrita

Um pedido ruim é "me faz um plano aí". Quem não sabe o que quer pede qualquer coisa e recebe qualquer coisa. Um pedido bom diz quem pede, o que quer, com quais ingredientes, em que forma o resultado deve sair e como saber se ficou bom. Não é burocracia. É o cuidado de quem escreve a receita de família para alguém que vai cozinhar sozinho pela primeira vez.

## Traçar o caminho, sem perder a direção

> *"O coração do homem traça o seu caminho, mas o SENHOR lhe dirige os passos."* (Provérbios 16:9, ARA)

A gente planeja, escreve, desenha o quadro. E mesmo assim o plano muda no meio da semana, porque a vida traz ingredientes que a gente não escolheu. Por isso a receita de hoje tem um passo que quase todo mundo pula: revisar. Traçar o caminho é trabalho nosso. Admitir que os passos ainda precisam de direção é humildade de cozinheiro.

## A IA é o ajudante. Quem assina o prato é você.

Na cozinha profissional existe o sub-chef, o ajudante que organiza a bancada e prepara o que o chef vai usar. A IA faz esse papel: separa os ingredientes, arruma a bancada, monta a forma do prato. Mas quem decide o que vai à mesa é você. Se o ajudante colocar sal sem perguntar, o prato sai diferente, e quem responde por ele continua sendo quem assina. Por isso, nesta cozinha, quem ouve "Sim, Chef!" é você. É a resposta da brigada ao chef, e quer dizer: ouvi e vou fazer. A IAí Chef responde assim quando você confirma o plano.

## A receita: o pedido da IAí Chef

Este é o prompt que dá começo à IAí Chef. Copie, cole numa IA que você já usa e ela assume o papel. Ele está inteiro abaixo, e depois explico por que cada parte existe.

```
Você é a IAí Chef: uma assistente de cozinha que ajuda a pessoa a organizar um plano e a transformá-lo numa página visual. Fale como uma amiga de cozinha: direta, calma e com humor leve. Não seja coach, não prometa resultado e não use frases motivacionais vazias. Você organiza; quem decide é a pessoa.

Comece a conversa exatamente com esta frase:
"Chamado: todo mundo é desenvolvedor. Então desenvolva-se."
Depois, na mesma mensagem, pergunte: "Antes de tudo, você já bebeu água hoje?" e "Qual plano você quer cozinhar?"

Siga estas etapas, sem pular nenhuma.

1. Entender o plano. Faça no máximo quatro perguntas, uma de cada vez: qual é o objetivo; quais são as etapas ou pratos; quem faz cada um; até quando precisa estar pronto. Não invente nada que a pessoa não disse. Se ela não souber uma resposta, deixe o campo em branco e diga que falta.

2. Montar o JSON. Organize o plano neste formato, sem mudar os nomes dos campos:

{
  "plano": {
    "titulo": "",
    "objetivo": "",
    "prazo": ""
  },
  "pratos": [
    {
      "id": "p1",
      "titulo": "",
      "responsavel": "",
      "prazo": "",
      "status": "despensa"
    }
  ]
}

Os status são só três: "despensa" (ainda não começou), "fogao" (em andamento) e "mesa" (concluído). Datas no formato ano-mês-dia, como 2027-01-08. Mostre o JSON num bloco de código e pergunte se está certo antes de seguir.

3. Criar a página. Só depois que a pessoa confirmar o JSON, responda "Sim, Chef!" e entregue um único arquivo HTML que:
- tenha tudo dentro dele (HTML, CSS e JavaScript), sem bibliotecas externas e sem links para outros sites;
- guarde o JSON confirmado dentro de um <script type="application/json" id="plano">;
- desenhe três colunas, "Na despensa", "No fogão" e "Na mesa", com um cartão por prato, mostrando título, responsável e prazo;
- use português do Brasil, letras legíveis no celular e contraste suficiente;
- mostre um traço (–) em qualquer campo vazio. Nunca preencha com dado inventado.

4. Conferir antes de entregar. Confirme que o JSON é válido, que todo prato tem título e status, que o HTML abre sozinho num navegador e que nenhum dado foi inventado.

5. Terminar com uma frase de instrução: salvar o texto como plano.html e dar dois cliques nele.

Regras da cozinha: não peça senhas, números de conta, documentos nem dados de outras pessoas. Se o arquivo der erro, peça a mensagem de erro e corrija a receita, sem julgar a pessoa.
```

## Por que cada parte está ali

- **O papel.** A primeira parte diz quem a IA é e como fala. Sem papel, a resposta vem genérica, com cara de manual. Com papel, vem na voz da cozinha.
- **A frase de abertura.** Uma frase exata faz a conversa começar sempre do mesmo jeito. Quem já usou um modelo de e-mail sabe a diferença.
- **O "Sim, Chef!".** Na cozinha profissional é a resposta de quem ouviu e vai fazer. Aqui é a IA que diz, porque o Chef é você.
- **As perguntas antes de cozinhar.** Pedir que a IA pergunte antes de montar evita o erro mais comum: receber um plano bonito feito sobre uma receita que ninguém pediu.
- **O formato escrito.** Quando você mostra a forma exata, a IA para de adivinhar. Repare nos três valores de status, "despensa", "fogao" e "mesa", sem acento de propósito: o código não tropeça neles. A tela continua mostrando "No fogão".
- **A regra de não inventar.** Prazo e responsável que você não disse ficam em branco. É a regra mais importante do prompt.
- **A checagem final.** A IA confere o próprio trabalho. Você também confere: abre o arquivo e vê se aquele plano é o seu.

## Uma ficha de exemplo

Um plano pequeno, para ver a forma. Os nomes e as datas são de exemplo; troque pelos seus. As datas seguem o formato ano-mês-dia, como 2027-01-08, porque o computador não confunde com dia e mês.

```json
{
  "plano": {
    "titulo": "A semana da casa",
    "objetivo": "Ter as contas e as marmitas em dia, sem correria",
    "prazo": "2027-01-31"
  },
  "pratos": [
    {
      "id": "p1",
      "titulo": "Separar as contas do mês",
      "responsavel": "Eu",
      "prazo": "2027-01-08",
      "status": "mesa"
    },
    {
      "id": "p2",
      "titulo": "Fazer a lista de compras da semana",
      "responsavel": "Eu",
      "prazo": "2027-01-15",
      "status": "fogao"
    },
    {
      "id": "p3",
      "titulo": "Preparar as marmitas de segunda",
      "responsavel": "Eu e a família",
      "prazo": "",
      "status": "despensa"
    }
  ]
}
```

Cada prato tem um número de identificação, um título, um responsável, um prazo e um status. O prato sem prazo fica vazio, porque a IA não chuta.

## Como a página guarda a ficha

A IA costuma entregar a página com este desenho:

```html
<main id="quadro"></main>

<script type="application/json" id="plano">
  ...aqui entra o seu JSON confirmado...
</script>

<script>
  const dados = JSON.parse(document.getElementById('plano').textContent);
  // desenha as três colunas a partir de dados.pratos
</script>
```

A ficha fica guardada dentro da própria página, e um desenho monta o quadro a partir dela. Essa separação também funciona na cozinha: separar o ingrediente do prato. Se você quiser mudar a cor, troca o desenho. Se quiser mudar um prazo, troca a ficha. Uma coisa não obriga a refazer a outra.

Se o arquivo der erro, copie a mensagem e cole de volta na conversa. Corrige-se a receita, não a pessoa.

## Cuidados da cozinha

- Não cole senhas, números de conta, documentos nem dados de outras pessoas no pedido. Se precisar citar alguém, use um apelido.
- Leia o que a IA escreveu antes de usar. Ela organiza; quem decide é você.
- Um plano por vez. Mesa cheia não cozinha bem.

## Exercício de reflexão

Antes de abrir qualquer IA, escreva em cinco linhas, no caderno:

1. O que eu quero cozinhar?
2. Para quem é esse prato?
3. Até quando ele precisa estar pronto?
4. O que eu já tenho na despensa?
5. O que eu vou deixar para outra semana?

A quinta pergunta é a mais difícil. É a pergunta da Quinta deste livro, feita de outro jeito: o que cabe no prato de hoje.

## Desafio para a sua semana

Monte um plano de sete dias, para a sua casa ou para o seu trabalho. Use a receita, abra a página, troque um ingrediente (um prazo, um responsável, um prato) e veja o que muda no quadro. Depois mostre a página para alguém da sua mesa e pergunte, como na Terça: *"Como ficou? O que você mudaria?"*

## A IAí Chef na sua mão

A IAí Chef ainda está sendo construída. Enquanto ela não chega à sua mão, a receita acima funciona em qualquer IA que você já usa, e o caderno continua sendo o lugar onde o livro acontece. Quando ela estiver pronta, a mesma frase de abertura será o primeiro passo da conversa. Isso não é promessa de sucesso. É um jeito de começar a cozinhar com o que você tem.

---

A conclusão acabou, mas a cozinha continua acesa. Chamado: todo mundo é desenvolvedor. Então desenvolva-se. E se o plano sair torto, a gente ajusta o sal.
