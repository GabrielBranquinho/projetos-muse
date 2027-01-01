# Workflow — Auditor antes do pronto — quem faz não declara pronto sozinho

## Para que serve este arquivo, em linguagem simples

Este arquivo mostra a ordem em que as coisas acontecem, do pedido até o registro fechado, para você conferir o fluxo inteiro antes da primeira execução e saber onde cada portão para o processo. A regra completa está no [`SKILL.md`](SKILL.md); aqui é o mapa do caminho.

É a regra de que quem fez o trabalho não é quem diz que ele está pronto. Um segundo agente (ou uma segunda pessoa), que não participou da execução, confere o resultado como quem vai usar: abre, clica, testa os caminhos de erro, compara número com a fonte e só então aprova, reprova ou declara o que não deu para testar. Leitura de volta de quem executou continua sendo necessária, mas ela prova que o executor leu o que fez — não prova que está certo, porque quem errou lê o próprio erro como se fosse acerto.

## Antes de começar: o que precisa existir

- Entrevista de adaptação respondida e confirmada (perguntas no [`SKILL.md`](SKILL.md)).
- Configuração sua a partir do [`CONFIG.example.yaml`](CONFIG.example.yaml), fora de repositório público.
- Critério de pronto registrado antes de executar, com denominador quando houver contagem.
- Canal de aviso e de veredito combinados; exceção permanente nomeada (gasto, comercial, sensível, apagar: decisão do dono).

## Fluxo passo a passo

1. Registrar o critério de pronto antes de executar, com denominador quando houver contagem (quantos itens, quais, até quando).
2. Executar e fazer a leitura de volta do executor: arquivo, publicação ou estado conferido na fonte, não na memória.
3. Passar ao auditor separado o item, o critério, a evidência e a lista de regras de erro aplicáveis — sem a conclusão do executor como premissa.
4. Auditor confere fonte e contagem por leitura real e, se for interativo, testa fisicamente cada controle e caminho de erro enumerado.
5. Veredito registrado: aprovado, reprovado com defeito concreto, ou pendente nomeando o que não foi testado.
6. Reprovado corrige e volta para reauditoria do ponto corrigido; aprovado só então é declarado pronto, com a cobertura junto.

Cada etapa registra o que fez antes de passar para a seguinte: estado externo atualizado no mesmo ciclo é o que permite retomar depois de queda, troca de agente ou pausa longa sem reconstruir da memória.

## Portões de aprovação (resumo)

- Sem auditor separado, ninguém declara "pronto auditado": declara-se "executado, não auditado e pendente".
- Print ou evidência visual do dono vence texto extraído e instrumento do auditor quando divergem; investiga-se a divergência, não se defende o instrumento.
- Nota só a partir do teste feito, sem inflar; o defeito que impede a nota maior é nomeado.
- Erro que o dono acha usando o produto reabre o pronto, mesmo com auditoria anterior aprovada.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## Limites, com caso concreto

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.

## Critério de pronto e evidência

Fluxo fechado é: etapas executadas na ordem, portões respeitados, leitura de volta na fonte, registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) atualizado e não verificado nomeado. Medir por período: itens auditados sobre itens entregues (denominador), defeitos achados pelo auditor antes da entrega, defeitos achados pelo dono depois da entrega (o número que precisa tender a zero), reauditorias por item e pendências de teste no aparelho abertas. Sem denominador, "auditei tudo" é frase, não medição.

## Privacidade

Registro real, dado pessoal e credencial ficam fora de arquivo público; exemplo é fictício e declarado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Erros comuns e bloqueios

- **Auditor que só lê o relatório do executor:** ele confirma a narrativa em vez de conferir o item; correção: auditor recebe item, critério e evidência bruta, e confere na fonte antes de ler a conclusão.
- **Aprovar por captura de tela:** captura mostra um estado, não o fluxo; botão que não responde, campo que aceita vazio e estado que some ao recarregar só aparecem usando. Correção: teste físico enumerado, controle a controle.
- **Cobertura sem denominador:** "testei tudo" sem lista do enumerado não diz nada; correção: enumerar antes, reportar testados sobre enumerados e nomear o não testado.
- **Reauditoria só do conserto isolado:** o ponto corrigido pode quebrar o vizinho; correção: retestar o fluxo inteiro em que o defeito apareceu, não só a linha alterada.
- **Declarar pronto por cansaço:** depois de várias voltas, a tentação é fechar; correção: veredito pendente declarado é saída legítima, pronto fingido não é.

Bloqueio de fonte, conta ou plataforma para só aquela parte da execução, com o fato registrado e a conduta declarada; tentativa repetida em loop contra bloqueio é defeito, não persistência.

## Perguntas frequentes

**Precisa de outro agente mesmo para coisa pequena?** Precisa de separação proporcional: coisa pequena pode ser conferida por uma segunda passada fria, sem o contexto da execução, contra critério escrito — mas quem executou relendo o próprio trabalho no mesmo fôlego não é auditoria, e o registro deve dizer qual separação houve.

**E se o auditor reprovar algo que o dono quer publicar mesmo assim?** A decisão final é do dono, com o defeito nomeado na frente dele; o registro guarda reprovação, decisão e motivo. O que o método proíbe é esconder a reprovação, não o dono decidir.

**Auditoria atrasa a entrega?** Atrasa a declaração de pronto, não necessariamente a entrega: item pode ir com pendência declarada quando o dono decide. O custo que ela evita é o defeito achado pelo público, pelo cliente ou pelo recrutador — esse sim atrasa tudo.

## Alternativas descartadas e por quê

Alternativas descartadas: autoauditoria do executor (rápida, mas cega para o próprio erro — foi o padrão que deixou defeito chegar ao dono); auditoria só amostral sem declarar amostra (diagnostica, não prova); checklist sem teste físico em produto interativo (confere intenção, não comportamento). A escolha aqui é separação real com profundidade proporcional e cobertura declarada, porque o custo do defeito pós-entrega é sistematicamente maior que o custo da conferência antes.
