# Metodologia de análise — Auditor antes do pronto — quem faz não declara pronto sozinho

## Para que serve, em linguagem simples

Medir se o método está funcionando sem inventar número: o que contar, com que denominador, em que período e que decisão cada número sustenta. Roteiro de teste é uma coisa ([`TESTES.md`](../TESTES.md)); resultado medido é outra, e os dois nunca se confundem.

É a regra de que quem fez o trabalho não é quem diz que ele está pronto. Um segundo agente (ou uma segunda pessoa), que não participou da execução, confere o resultado como quem vai usar: abre, clica, testa os caminhos de erro, compara número com a fonte e só então aprova, reprova ou declara o que não deu para testar. Leitura de volta de quem executou continua sendo necessária, mas ela prova que o executor leu o que fez — não prova que está certo, porque quem errou lê o próprio erro como se fosse acerto.

## O que se mede

Medir por período: itens auditados sobre itens entregues (denominador), defeitos achados pelo auditor antes da entrega, defeitos achados pelo dono depois da entrega (o número que precisa tender a zero), reauditorias por item e pendências de teste no aparelho abertas. Sem denominador, "auditei tudo" é frase, não medição.

Toda contagem declara população, período e fonte. Conta que não fecha (partes somando diferente do total) é defeito do registro ou do critério, e se corrige na fonte — nunca ajustando o número derivado à mão.

## Como decidir o ajuste com esses números

- Denominador pequeno não sustenta taxa nem tendência: amostra mínima se declara como amostra insuficiente, sem conclusão de formato ou de método.
- Número piorando com o método aplicado é evidência contra o desenho atual, não contra quem mediu: ajusta-se o desenho ou encerra-se o teste no número combinado.
- Tempo economizado só com medição antes/depois no uso real; sem referência comparável, declara-se não estimado.
- Agregado que sai para material público é datado e sanitizado, sem empresa, pessoa ou desfecho individual.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## Limites desta metodologia

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.
