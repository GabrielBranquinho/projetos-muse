# Modelo de registro — Auditor antes do pronto — quem faz não declara pronto sozinho

Copie este modelo para o seu registro real, fora de repositório público. Uma entrada por execução, atualizada no mesmo ciclo em que a coisa acontece — registro escrito depois, de memória, é onde o erro entra.

## Campos de cada entrada

| Campo | O que registrar |
|---|---|
| Data e hora | Quando executou, com fuso |
| Objetivo e critério | O que era para acontecer e como se confirma, com denominador quando houver contagem |
| O que foi feito | Etapas executadas, na ordem, um recurso por vez |
| Evidência | Onde conferir na fonte (arquivo, tela, leitura de volta), não a sensação de que fez |
| Números-fonte | Contagens com denominador e data; número sem fonte não entra |
| Portões | Aprovações pedidas e recebidas, com o conteúdo exato quando for publicação ou envio |
| Erros e bloqueios | Fato, causa quando conhecida e conduta; bloqueio de fonte para só aquela fonte |
| Não verificado | O que não deu para conferir, nomeado — nunca omitido em silêncio |
| Próxima ação | O que falta, com dono e vencimento |

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

Entrada fictícia correspondente: data e hora registradas; objetivo e critério como combinados na entrevista; etapas na ordem do [`WORKFLOW.md`](../WORKFLOW.md); evidência apontando para a fonte conferida; números com denominador; portões respeitados; erro ou bloqueio registrado com a conduta; não verificado nomeado; próxima ação com dono e prazo. Nenhum dado do exemplo existe.

## Regras do registro

- Atualizar no mesmo ciclo, antes de declarar pronto; paralelismo sem estado externo atualizado é proibido.
- Corrigir registro errado com delta datado, sem apagar o histórico do erro.
- Agregado público só com número datado e sanitizado, sem dado específico de operação.
- Medir por período: itens auditados sobre itens entregues (denominador), defeitos achados pelo auditor antes da entrega, defeitos achados pelo dono depois da entrega (o número que precisa tender a zero), reauditorias por item e pendências de teste no aparelho abertas. Sem denominador, "auditei tudo" é frase, não medição.
