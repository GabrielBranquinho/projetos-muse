# Modelo de registro — Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar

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

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal.

Entrada fictícia correspondente: data e hora registradas; objetivo e critério como combinados na entrevista; etapas na ordem do [`WORKFLOW.md`](../WORKFLOW.md); evidência apontando para a fonte conferida; números com denominador; portões respeitados; erro ou bloqueio registrado com a conduta; não verificado nomeado; próxima ação com dono e prazo. Nenhum dado do exemplo existe.

## Regras do registro

- Atualizar no mesmo ciclo, antes de declarar pronto; paralelismo sem estado externo atualizado é proibido.
- Corrigir registro errado com delta datado, sem apagar o histórico do erro.
- Agregado público só com número datado e sanitizado, sem dado específico de operação.
- Medir por período: achados coletados (denominador), apresentados em lote, aprovados para teste, testes com resultado medido, formatos encerrados sem resultado, descartes por segurança/licença/utilidade separados e alertas imediatos que eram de fato urgentes. Sem denominador, "o radar achou muita coisa boa" é impressão.
