# Limitações — Auditor antes do pronto — quem faz não declara pronto sozinho

Limite declarado com caso concreto vale mais que promessa ampla: é o que permite decidir onde o método serve e onde ele não serve, antes de gastar tempo ou confiança.

É a regra de que quem fez o trabalho não é quem diz que ele está pronto. Um segundo agente (ou uma segunda pessoa), que não participou da execução, confere o resultado como quem vai usar: abre, clica, testa os caminhos de erro, compara número com a fonte e só então aprova, reprova ou declara o que não deu para testar. Leitura de volta de quem executou continua sendo necessária, mas ela prova que o executor leu o que fez — não prova que está certo, porque quem errou lê o próprio erro como se fosse acerto.

## Limites, um a um

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.

## O que o método não promete

- Não promete resultado de mercado, de plataforma ou de terceiros: organiza processo, decisão e evidência; o desfecho continua dependendo do mundo.
- Não substitui aprovação do dono em gasto, comercial, sensível, publicação em nome dele ou exclusão.
- Não transforma registro em verdade: registro errado com formato bonito continua errado, e a conferência é sempre contra a fonte.
- Não dispensa o teste no uso real do dono: piora percebida no uso reprova e reverte, mesmo com conferência técnica verde.

## Exemplo de limite em ação (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## Erros comuns que parecem limite do método

- **Auditor que só lê o relatório do executor:** ele confirma a narrativa em vez de conferir o item; correção: auditor recebe item, critério e evidência bruta, e confere na fonte antes de ler a conclusão.
- **Aprovar por captura de tela:** captura mostra um estado, não o fluxo; botão que não responde, campo que aceita vazio e estado que some ao recarregar só aparecem usando. Correção: teste físico enumerado, controle a controle.
- **Cobertura sem denominador:** "testei tudo" sem lista do enumerado não diz nada; correção: enumerar antes, reportar testados sobre enumerados e nomear o não testado.
- **Reauditoria só do conserto isolado:** o ponto corrigido pode quebrar o vizinho; correção: retestar o fluxo inteiro em que o defeito apareceu, não só a linha alterada.
- **Declarar pronto por cansaço:** depois de várias voltas, a tentação é fechar; correção: veredito pendente declarado é saída legítima, pronto fingido não é.

## Alternativas descartadas

Alternativas descartadas: autoauditoria do executor (rápida, mas cega para o próprio erro — foi o padrão que deixou defeito chegar ao dono); auditoria só amostral sem declarar amostra (diagnostica, não prova); checklist sem teste físico em produto interativo (confere intenção, não comportamento). A escolha aqui é separação real com profundidade proporcional e cobertura declarada, porque o custo do defeito pós-entrega é sistematicamente maior que o custo da conferência antes.
