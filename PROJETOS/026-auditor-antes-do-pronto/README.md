# 026 — Auditor antes do pronto — quem faz não declara pronto sozinho

É a regra de que quem fez o trabalho não é quem diz que ele está pronto. Um segundo agente (ou uma segunda pessoa), que não participou da execução, confere o resultado como quem vai usar: abre, clica, testa os caminhos de erro, compara número com a fonte e só então aprova, reprova ou declara o que não deu para testar. Leitura de volta de quem executou continua sendo necessária, mas ela prova que o executor leu o que fez — não prova que está certo, porque quem errou lê o próprio erro como se fosse acerto. Dificuldade de adoção: **média-alta** — o método exige disciplina de registro e portão, e reprovação ou espera fazem parte normal do processo, não são falha pessoal.

- Categoria: Governança / método (Ferramentas de produtividade e análise)
- Estado: método documentado e reproduzível nesta pasta, publicado em 01/01/2027; a evidência de cada execução fica no registro de quem usa

## Como usar

1. Baixe o [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente de IA (Muse, Claude Code ou outra). Ele é autossuficiente: mecanismo, entrevista de adaptação, exemplo preenchido, portões e limites.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) trocando cada placeholder `<...>` pelos seus dados e critérios.
3. Responda à entrevista de adaptação antes da primeira execução; campo sem resposta vira pergunta, nunca invenção.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores; os comentários dizem o que cada chave recebe e o que acontece se errar.
5. Na primeira execução, confira o registro gerado contra a fonte real (leitura de volta) antes de deixar o método rodar sozinho nos ciclos seguintes.

Sem conectores, o método continua de pé com o que você fornecer (links, exportações, listas), declarando o que ficou sem verificar. Sem agendamento, cada execução é disparada por você.

## Exemplo de uso completo (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa e autossuficiente.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do início ao fim, na ordem em que acontece, com entrada e saída por etapa.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para colar na sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — variáveis comentadas, só com placeholders e padrões seguros.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de execução, com exemplo preenchido fictício.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — critério de fechamento item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — o que medir, com denominador e contas que precisam fechar.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável (entrada, ação, resultado esperado, evidência), distinto de resultado medido.
- [`LIMITACOES.md`](LIMITACOES.md) — limites do método, cada um com caso concreto e mitigação.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público e como conferir antes de publicar.


## Como funciona por dentro (técnico)

- **auditoria separada de verdade:** o auditor não executou, não ajudou a executar e recebe o item, o critério de pronto e a lista de erros anteriores que se aplicam; sem agente separado disponível, o item fica declarado "não auditado e pendente", nunca "pronto" por presunção.
- **profundidade proporcional ao risco:** item pequeno audita pequeno, mas nenhum item audita zero: uma mensagem confere destinatário, texto exato e fato citado; um produto interativo confere cada controle; uma publicação confere número, link e formatação como o leitor vê.
- **teste físico como pessoa:** em produto interativo (página, aplicativo, painel, automação com tela), enumerar abas, botões, formulários e fluxos antes de testar e executar cada um, incluindo campo vazio, resposta errada, cancelar, voltar, trocar de item no meio, recarregar e largura estreita e larga; aprovar por leitura de código ou captura de tela reprova.
- **conferência contra erros anteriores:** cada erro conhecido vira regra de teste permanente: número só da fonte conferida por leitura real, fato/inferência/proposta rotulados, contexto zero para leitor novo, nenhum campo fora do escopo alterado, limite real da plataforma na tela certa.
- **cobertura declarada:** o relatório lista o que foi testado com evidência, o que não foi testado e por quê; item que só existe no aparelho do dono (áudio real, gesto, instalação) fica pendente de teste no aparelho, nunca aprovado porque "deveria funcionar".
- **correção, reauditoria e regra nova:** erro achado corrige, o ponto corrigido é reauditado no mesmo fluxo em que o defeito apareceu e a regra nova entra no mesmo ciclo no lugar que será consultado antes da próxima ação igual; conserto do executor, sozinho, não fecha o item.

## Limites principais

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.

## Critério de pronto e evidência

Uma execução está pronta quando o critério registrado antes foi conferido na fonte, os portões foram respeitados, o registro foi atualizado no mesmo ciclo e o não verificado está nomeado. Medir por período: itens auditados sobre itens entregues (denominador), defeitos achados pelo auditor antes da entrega, defeitos achados pelo dono depois da entrega (o número que precisa tender a zero), reauditorias por item e pendências de teste no aparelho abertas. Sem denominador, "auditei tudo" é frase, não medição.

## Privacidade

Sua ficha real e seus registros ficam fora de qualquer repositório público. Nunca entram em registro compartilhável: documento, telefone, endereço completo, credencial ou dado de contato de terceiro. Senha só pelo cofre do ambiente ou digitada por você. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 024 audita uma coleção inteira por lotes contra um padrão de qualidade; este 026 audita cada entrega antes do pronto, qualquer que seja o tipo. O 022 registra estado e verificação; o 026 é quem reprova. Juntos: executar, registrar, auditar separado, só então declarar pronto.

## Erros comuns

- **Auditor que só lê o relatório do executor:** ele confirma a narrativa em vez de conferir o item; correção: auditor recebe item, critério e evidência bruta, e confere na fonte antes de ler a conclusão.
- **Aprovar por captura de tela:** captura mostra um estado, não o fluxo; botão que não responde, campo que aceita vazio e estado que some ao recarregar só aparecem usando. Correção: teste físico enumerado, controle a controle.
- **Cobertura sem denominador:** "testei tudo" sem lista do enumerado não diz nada; correção: enumerar antes, reportar testados sobre enumerados e nomear o não testado.
- **Reauditoria só do conserto isolado:** o ponto corrigido pode quebrar o vizinho; correção: retestar o fluxo inteiro em que o defeito apareceu, não só a linha alterada.
- **Declarar pronto por cansaço:** depois de várias voltas, a tentação é fechar; correção: veredito pendente declarado é saída legítima, pronto fingido não é.

## Perguntas frequentes

**Precisa de outro agente mesmo para coisa pequena?** Precisa de separação proporcional: coisa pequena pode ser conferida por uma segunda passada fria, sem o contexto da execução, contra critério escrito — mas quem executou relendo o próprio trabalho no mesmo fôlego não é auditoria, e o registro deve dizer qual separação houve.

**E se o auditor reprovar algo que o dono quer publicar mesmo assim?** A decisão final é do dono, com o defeito nomeado na frente dele; o registro guarda reprovação, decisão e motivo. O que o método proíbe é esconder a reprovação, não o dono decidir.

**Auditoria atrasa a entrega?** Atrasa a declaração de pronto, não necessariamente a entrega: item pode ir com pendência declarada quando o dono decide. O custo que ela evita é o defeito achado pelo público, pelo cliente ou pelo recrutador — esse sim atrasa tudo.

## Alternativas descartadas

Alternativas descartadas: autoauditoria do executor (rápida, mas cega para o próprio erro — foi o padrão que deixou defeito chegar ao dono); auditoria só amostral sem declarar amostra (diagnostica, não prova); checklist sem teste físico em produto interativo (confere intenção, não comportamento). A escolha aqui é separação real com profundidade proporcional e cobertura declarada, porque o custo do defeito pós-entrega é sistematicamente maior que o custo da conferência antes.
