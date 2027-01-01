---
name: auditor-antes-do-pronto
description: Audita tudo o que será declarado pronto com agente separado de quem executou, teste físico de uso real em produto interativo, conferência contra erros anteriores e cobertura declarada, corrigindo e reauditando antes do pronto.
---

# Auditor antes do pronto — quem faz não declara pronto sozinho — SKILL

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação antes de começar e nunca presumir os dados do autor original.

## O que é, em linguagem simples

É a regra de que quem fez o trabalho não é quem diz que ele está pronto. Um segundo agente (ou uma segunda pessoa), que não participou da execução, confere o resultado como quem vai usar: abre, clica, testa os caminhos de erro, compara número com a fonte e só então aprova, reprova ou declara o que não deu para testar. Leitura de volta de quem executou continua sendo necessária, mas ela prova que o executor leu o que fez — não prova que está certo, porque quem errou lê o próprio erro como se fosse acerto.

## Quando usar e quando não usar

Use quando o problema descrito acima é real no seu trabalho e você quer o método com portões, registro e limite declarado. Não use como promessa de resultado, não use para pular aprovação de gasto, publicação ou ação em nome de outra pessoa, e não use com dado factual faltante completado pelo valor plausível: campo sem resposta vira pergunta exata ao dono.

## Entrevista de adaptação (antes de começar)

1. O que você entrega que precisa de auditoria (publicação, produto, documento, automação, resposta com número)?
2. Quem pode ser o auditor separado (outro agente, outra pessoa) e o que ele recebe como critério de pronto?
3. Quais erros já aconteceram e precisam virar regra de teste permanente?
4. O que só dá para testar no seu aparelho ou na sua conta, e como isso fica declarado?
5. Qual é o canal do veredito (aprovado, reprovado com defeito nomeado, pendente com motivo)?

Registre as respostas em uma ficha de configuração e confirme com o dono antes da primeira execução. Placeholder sem resposta conhecida fica vazio e vira pergunta quando necessário, nunca invenção.

## O mecanismo, peça por peça

- **auditoria separada de verdade:** o auditor não executou, não ajudou a executar e recebe o item, o critério de pronto e a lista de erros anteriores que se aplicam; sem agente separado disponível, o item fica declarado "não auditado e pendente", nunca "pronto" por presunção.
- **profundidade proporcional ao risco:** item pequeno audita pequeno, mas nenhum item audita zero: uma mensagem confere destinatário, texto exato e fato citado; um produto interativo confere cada controle; uma publicação confere número, link e formatação como o leitor vê.
- **teste físico como pessoa:** em produto interativo (página, aplicativo, painel, automação com tela), enumerar abas, botões, formulários e fluxos antes de testar e executar cada um, incluindo campo vazio, resposta errada, cancelar, voltar, trocar de item no meio, recarregar e largura estreita e larga; aprovar por leitura de código ou captura de tela reprova.
- **conferência contra erros anteriores:** cada erro conhecido vira regra de teste permanente: número só da fonte conferida por leitura real, fato/inferência/proposta rotulados, contexto zero para leitor novo, nenhum campo fora do escopo alterado, limite real da plataforma na tela certa.
- **cobertura declarada:** o relatório lista o que foi testado com evidência, o que não foi testado e por quê; item que só existe no aparelho do dono (áudio real, gesto, instalação) fica pendente de teste no aparelho, nunca aprovado porque "deveria funcionar".
- **correção, reauditoria e regra nova:** erro achado corrige, o ponto corrigido é reauditado no mesmo fluxo em que o defeito apareceu e a regra nova entra no mesmo ciclo no lugar que será consultado antes da próxima ação igual; conserto do executor, sozinho, não fecha o item.

## Como usar, passo a passo

1. Registrar o critério de pronto antes de executar, com denominador quando houver contagem (quantos itens, quais, até quando).
2. Executar e fazer a leitura de volta do executor: arquivo, publicação ou estado conferido na fonte, não na memória.
3. Passar ao auditor separado o item, o critério, a evidência e a lista de regras de erro aplicáveis — sem a conclusão do executor como premissa.
4. Auditor confere fonte e contagem por leitura real e, se for interativo, testa fisicamente cada controle e caminho de erro enumerado.
5. Veredito registrado: aprovado, reprovado com defeito concreto, ou pendente nomeando o que não foi testado.
6. Reprovado corrige e volta para reauditoria do ponto corrigido; aprovado só então é declarado pronto, com a cobertura junto.

## Portões de aprovação

- Sem auditor separado, ninguém declara "pronto auditado": declara-se "executado, não auditado e pendente".
- Print ou evidência visual do dono vence texto extraído e instrumento do auditor quando divergem; investiga-se a divergência, não se defende o instrumento.
- Nota só a partir do teste feito, sem inflar; o defeito que impede a nota maior é nomeado.
- Erro que o dono acha usando o produto reabre o pronto, mesmo com auditoria anterior aprovada.

Gastar qualquer valor, decisão comercial ou sensível, publicar em nome do dono e apagar dados são sempre decisão do dono, com o conteúdo exato na frente. "PARAR TUDO" suspende execuções e agendamentos.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real. Todos os nomes e valores do exemplo são inventados para mostrar o método funcionando; não são dados de ninguém, e biografia real disfarçada de exemplo reprova.

## Configuração de exemplo (placeholders)

Ver [`CONFIG.example.yaml`](CONFIG.example.yaml) ao lado desta skill: cada chave comentada diz o que recebe e o que acontece se errar. Configuração real, com dado seu, fica fora de repositório público.

## Template embutido

O registro de cada execução usa [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com exemplo preenchido fictício. Registro é evidência: sem ele, o que aconteceu é memória, e memória não audita.

## Critério de pronto e evidência

Pronto é: critério registrado antes, execução com leitura de volta na fonte, portões respeitados, registro atualizado no mesmo ciclo e limites declarados com o não verificado nomeado. A conferência item a item está em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e o roteiro executável em [`TESTES.md`](TESTES.md). Medir por período: itens auditados sobre itens entregues (denominador), defeitos achados pelo auditor antes da entrega, defeitos achados pelo dono depois da entrega (o número que precisa tender a zero), reauditorias por item e pendências de teste no aparelho abertas. Sem denominador, "auditei tudo" é frase, não medição.

## Limites honestos

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md).

## Privacidade

Dado pessoal, credencial, documento e registro real de operação ficam fora de arquivo público: exemplo é fictício e declarado, configuração é placeholder, documento só aparece mascarado com X. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 024 audita uma coleção inteira por lotes contra um padrão de qualidade; este 026 audita cada entrega antes do pronto, qualquer que seja o tipo. O 022 registra estado e verificação; o 026 é quem reprova. Juntos: executar, registrar, auditar separado, só então declarar pronto.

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
