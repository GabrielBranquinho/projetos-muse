# Modelo de registro — Contexto em pastas — memória portátil do agente, com registro antes da entrega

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

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo.

Entrada fictícia correspondente: data e hora registradas; objetivo e critério como combinados na entrevista; etapas na ordem do [`WORKFLOW.md`](../WORKFLOW.md); evidência apontando para a fonte conferida; números com denominador; portões respeitados; erro ou bloqueio registrado com a conduta; não verificado nomeado; próxima ação com dono e prazo. Nenhum dado do exemplo existe.

## Regras do registro

- Atualizar no mesmo ciclo, antes de declarar pronto; paralelismo sem estado externo atualizado é proibido.
- Corrigir registro errado com delta datado, sem apagar o histórico do erro.
- Agregado público só com número datado e sanitizado, sem dado específico de operação.
- Medir por período: tarefas roteadas sobre tarefas com estado (denominador), rota certa/errada, tamanho médio de contexto lido por tarefa, fichas defasadas achadas, retrabalhos por falta de contexto e falhas de sincronização. A estatística sai por script das linhas registradas; benefício que não aparece no número se declara e o desenho se ajusta.
