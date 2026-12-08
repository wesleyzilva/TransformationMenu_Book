# Processo único de revisão e correção

Versão 1, consolidada em 08/12/2026 a pedido do autor. Este documento continua a revisão cruzada iniciada em 06/12; vale para qualquer IA. Os onze critérios editoriais continuam no mesmo `PROMPT-REVISAO.md`.

## Onde cada informação mora

| Arquivo | Responsabilidade |
|---|---|
| `../AGENTS.md` | Entrada para os agentes, com a ordem de leitura |
| `LEIA-ME.md` | Este processo, único para todas as ferramentas |
| `ESTADO.json` | Rodada ativa, etapa, pacote atual e pendências |
| `PROMPT-REVISAO.md` | Os onze critérios e o formato do parecer |
| `../docs/instrucoes-do-projeto-colar.txt` | Voz, verdade dos relatos e regras editoriais |
| `rodada-NN-dia/RESPOSTA.md` | Parecer recebido, preservado com sua numeração |
| `rodada-NN-dia/VOLTA.md` | Decisão e evidência para cada apontamento |
| `rodada-NN-dia/versao-NN/MANIFESTO.json` | Arquivos e hashes da versão entregue à IA |
| `../docs/guia-do-autor.md`, seção 11 | Histórico das decisões do autor |

`CLAUDE.md` e `.github/copilot-instructions.md` são apenas atalhos para estas instruções. Não duplique critérios nesses arquivos. O histórico do guia explica decisões passadas; o estado atual fica em `ESTADO.json`.

## As mesmas cinco fontes

1. Cardápio: `capitulos/00-cardapio.md`.
2. Prólogo e Introdução: `capitulos/00-prologo-e-introducao.md`.
3. O capítulo e o apêndice do dia; no Sábado, também a ficha do jejum; na Quinta, também Cuide da Cabeça.
4. Conclusão: `capitulos/08-conclusao-e-finais.md`.
5. Pós-Conclusão: `capitulos/08c-pos-conclusao-iai-chef.md`.

O leitor deve conseguir ler esse conjunto isoladamente. Cada dia tem metodologia, ferramenta e pedra do caminho; seu apêndice segue a ficha técnica. As peças fixas corrigidas passam às próximas rodadas, sem alterar os pacotes históricos.

## Retomar, revisar, corrigir e conferir

1. **Retomar.** Leia o estado, o parecer e a volta antes de editar. O pedido do autor define a função. “Revisar” pede apontamentos; “corrigir” autoriza aplicar as correções pertinentes e registrá-las. Essa autorização não precisa ser pedida outra vez. Quando ele pedir ambos, revise antes de corrigir.
2. **Preparar.** Confirme o dia e as cinco fontes. Use os critérios existentes, sem criar notas, pesos, selos ou um segundo checklist editorial. Se faltar um fato, marque a dúvida; prossiga no que não depende dela. O autor pode escolher outra rodada sem declarar concluídas as anteriores.
3. **Preservar a versão.** Execute `python revisao/montar-pacote.py terca` (ou o dia ativo). Cada execução cria uma pasta `versao-NN`, nunca regrava um pacote. O script só monta o dia indicado no estado; para trocar de dia por pedido do autor, atualize primeiro a rodada, a etapa e os caminhos no estado. Use `null` em resposta e volta enquanto esses registros ainda não existirem.
4. **Revisar.** Entregue à IA as cinco fontes e o `COLAR-NA-IA.txt` da versão atual. Ele reúne o mesmo processo, as regras editoriais, o estado, os registros existentes e o prompt. A função revisora aponta e sugere; não reescreve sem pedido de correção.
5. **Registrar o parecer.** Preserve o `RESPOSTA.md` recebido. Na primeira revisão, ele fica na raiz da rodada. Pareceres seguintes ficam na pasta da versão que avaliaram. Achados já existentes conservam seus números; novos achados usam números seguintes, nunca reiniciam a contagem. Um parecer de conferência deve retomar todos os números anteriores, indicando resolvido ou pendente, para que nada desapareça. Atualize o caminho `resposta` no estado quando houver novo parecer.
6. **Aplicar.** Confira cada achado no manuscrito e corrija também seus reflexos nas peças fixas. Não transforme hipótese em lembrança, nem promessa de produto em funcionalidade entregue. Relatos fornecidos pelo autor podem compor o livro; não acrescente falas, tempos ou ações pessoais não confirmados.
7. **Registrar a volta.** Use `Nº | Estado | Alteração ou decisão | Evidência / pendência`, com uma linha para cada número do parecer, sem renumerar. Registre também decisões relevantes no guia do autor. Atualize as pendências e a etapa em `ESTADO.json`.
8. **Conferir.** Após as alterações e seus registros, monte uma nova versão e execute `python revisao/verificar.py`. Leia o conjunto novamente pelos mesmos onze critérios. Registre quais verificações ocorreram e quais dependem de pessoa, execução ou cozinha.
9. **Entregar e continuar.** Informe o que mudou, onde conferir, as pendências e a situação do remoto. Envie quando autorizado pelo autor. A troca de IA não abre outra revisão do zero: a próxima começa pelo estado e pela volta.

## Estados e pendências

Na volta, use apenas:

- `aplicado`: a correção descrita foi realizada e há evidência compatível com o alcance declarado.
- `parcial`: parte foi corrigida, mas resta uma confirmação ou teste; registre a pendência no estado.
- `pendente`: ainda depende de trabalho ou informação; registre a pendência no estado.
- `nao_aplicado`: decisão explícita e justificada de não adotar a sugestão.

Etapas da rodada: `preparacao`, `em_revisao`, `em_correcao`, `corrigida_com_pendencias`, `pronta_para_conferencia`, `encerrada`. Não use as duas últimas enquanto houver pendência obrigatória. Encerrar exige conferir a versão corrigida e registrar a evidência na volta; executar um script sozinho não encerra a revisão.

Cada pendência tem identificador, descrição, tipo, números dos achados envolvidos (ou lista vazia se não veio do parecer) e indicação de obrigatoriedade. Ausência de resposta do autor não resolve uma pendência.

## Versões preservadas e conferência técnica

Os `.txt`, `COLAR-NA-IA.txt` e pareceres antigos na raiz das rodadas ficam preservados como legado. A primeira nova pasta de uma rodada com pacote legado é `versao-02`. A opção antiga `--forcar` foi retirada: corrigir gera outra versão.

O manifesto registra o commit-base disponível e hashes SHA-256 das entradas e saídas, normalizados em UTF-8 com quebras LF. O conteúdo exportado vem dos arquivos de trabalho: pode incluir alterações posteriores ao commit-base. Não apresente o hash do commit como prova de que ele já contém essas alterações.

`verificar.py` confere integridade dos arquivos exportados, correspondência com as fontes atuais, cobertura dos números na volta e coerência das pendências. O script não avalia qualidade literária, verdade das memórias, exatidão de uma fonte externa ou funcionamento de uma receita. Se o manuscrito ou os registros mudarem depois da montagem, gere nova versão antes de entregar.

Os pacotes removem comentários HTML do manuscrito. Transcrições do autor, áudios e notas privadas não fazem parte da exportação; mantenha-os fora do repositório público ou na pasta ignorada `revisao/transcricoes-autor/`.

## Como começar em outra IA

Com acesso ao repositório, cole `revisao/INICIAR-AQUI.txt` e acrescente seu pedido. Sem acesso, anexe as cinco fontes indicadas pelo estado e cole o `COLAR-NA-IA.txt` da mesma versão. Não misture arquivos de versões diferentes. Nenhum modelo garante que seguirá as instruções; os registros permitem conferir o que ele fez e retomar o trabalho.

A numeração das rodadas permanece: 01 Sexta, 02 Sábado, 03 Domingo, 04 Segunda, 05 Terça, 06 Quarta e 07 Quinta. A Terça está ativa por escolha do autor; isso não encerra as anteriores.
