# Modelo de registro — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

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

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

Entrada fictícia correspondente: data e hora registradas; objetivo e critério como combinados na entrevista; etapas na ordem do [`WORKFLOW.md`](../WORKFLOW.md); evidência apontando para a fonte conferida; números com denominador; portões respeitados; erro ou bloqueio registrado com a conduta; não verificado nomeado; próxima ação com dono e prazo. Nenhum dado do exemplo existe.

## Regras do registro

- Atualizar no mesmo ciclo, antes de declarar pronto; paralelismo sem estado externo atualizado é proibido.
- Corrigir registro errado com delta datado, sem apagar o histórico do erro.
- Agregado público só com número datado e sanitizado, sem dado específico de operação.
- Medir por frente e período: intenções registradas (denominador), confirmadas, incertas abertas e idade delas, falhas com motivo, duplicações detectadas (meta zero) e recuperações que confirmaram sem repetir. Piloto em espelho de referência: 9 de 9 cenários de queda passaram em 23/12/2026, incluindo queda entre efeito e confirmação sem duplicar e o cenário de defeito achado por auditoria separada e corrigido no mesmo ciclo — número agregado e datado, sem dado de operação.
