# 027 — Contexto em pastas — memória portátil do agente, com registro antes da entrega

É dar ao agente uma memória que não mora na cabeça dele nem numa conversa só: uma pasta de contexto organizada por frente de trabalho (emprego, finanças, projetos, estudos), com um índice que diz onde está cada coisa e uma ficha por frente com regras, decisões e estado. Tarefa nova começa pelo índice, abre só a ficha da frente afetada e a fonte viva — não carrega o mundo inteiro nem chuta o que já foi decidido. E toda entrega é registrada na ficha antes de ser declarada pronta, para o próximo agente (ou você daqui a um mês) continuar sem reconstruir tudo. Dificuldade de adoção: **média-alta** — o método exige disciplina de registro e portão, e reprovação ou espera fazem parte normal do processo, não são falha pessoal.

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

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo.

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

- **índice roteador e ficha por frente:** o índice mapeia frente → pasta → ficha; a ficha guarda objetivo, regras, decisões, estado, próxima ação e onde conferir cada número; tarefa média, grande ou com estado começa pelo índice, por iniciativa do agente, sem esperar o dono mandar.
- **três lugares, três papéis:** sistema vivo manda no estado externo atual (publicação, agenda, candidatura); pasta de contexto guarda regra, decisão e estado por frente; ambiente local é área de trabalho e cache; repositório público é vitrine sanitizada; ferramenta de gestão é fila e visão derivada, nunca memória principal.
- **portão antes da escrita:** antes de qualquer escrita externa ou com estado — inclusive tarefa aparentemente pequena — abrir a ficha da frente e as regras permanentes, porque formato, cor e categoria podem estar na regra que a tarefa pequena dispensaria; regra que vive só num tópico solto está mal registrada e migra para a ficha no mesmo ciclo.
- **registro antes da entrega:** quem executa registra direto na ficha, depois dos testes e antes de declarar pronto: o que mudou e como, arquivos, erros, auditoria, números-fonte e onde conferir, decisões do dono com as palavras dele quando importam, estado antes e depois, como desfazer, superfícies novas e próxima ação com dono e vencimento; item não aplicável é marcado como não aplicável, nunca omitido em silêncio.
- **sincronização mecânica e backup de espaços:** sincronizar por script com hash, em lote e só do que mudou, sem gastar modelo quando nada mudou; falha ou divergência acorda o agente. Espaço/painel alterado e entregue ganha backup datado no mesmo ciclo (HTML que abre, arquivos e retrato de dados quando houver, com teste de abertura); dentro de ciclo de melhoria, backup só no ponto de controle combinado e antes de edição arriscada, nunca um por volta intermediária.
- **medição de benefício e reconciliação:** uma linha por tarefa roteada (rota certa ou errada, tamanho de contexto lido, ficha defasada, retrabalho, falha de sincronização), estatística calculada por script, nunca de cabeça; auditoria periódica reconcilia inventários local × pasta portátil e testa um agente frio que só tem a pasta.

## Limites principais

- Pasta de contexto não é fonte viva: estado externo atual se confere no sistema vivo, e resumo defasado declarado vale mais que resumo fingido de atual.
- Estrutura sem uso real vira arquivo morto: se a ficha não é aberta antes da escrita, o método não está aplicado, por mais bonita que a pasta esteja.
- Backup de espaço não sincroniza progresso marcado dentro dele nem substitui o dado do servidor; o retrato de dados vai separado e o limite é declarado.
- Medir benefício exige registrar a linha por tarefa; sem registro, "economiza contexto" é impressão, não evidência.

## Critério de pronto e evidência

Uma execução está pronta quando o critério registrado antes foi conferido na fonte, os portões foram respeitados, o registro foi atualizado no mesmo ciclo e o não verificado está nomeado. Medir por período: tarefas roteadas sobre tarefas com estado (denominador), rota certa/errada, tamanho médio de contexto lido por tarefa, fichas defasadas achadas, retrabalhos por falta de contexto e falhas de sincronização. A estatística sai por script das linhas registradas; benefício que não aparece no número se declara e o desenho se ajusta.

## Privacidade

Sua ficha real e seus registros ficam fora de qualquer repositório público. Nunca entram em registro compartilhável: documento, telefone, endereço completo, credencial ou dado de contato de terceiro. Senha só pelo cofre do ambiente ou digitada por você. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 015 organiza conversas por frente; o 018 organiza projeto grande em checklist autorizado; este 027 é a memória portátil que sustenta os dois — onde a regra mora para ser lida antes da ação. O 007 coordena o agente; o 027 guarda o que ele precisa lembrar entre sessões e entre agentes.

## Erros comuns

- **Ficha que ninguém abre:** estrutura bonita sem portão de leitura vira arquivo morto; correção: tarefa com estado começa pelo índice por iniciativa do agente, e a medição registra rota certa ou errada.
- **Resumo tratado como fonte viva:** estado externo muda e a ficha envelhece; correção: ficha guarda regra e onde conferir, estado atual se lê no sistema vivo, divergência se declara.
- **Registro depois da entrega:** de memória, o registro nasce errado; correção: registrar antes de declarar pronto, no mesmo ciclo, com números-fonte.
- **Tudo numa ficha só:** frente misturada carrega contexto alheio e vaza regra entre assuntos; correção: uma pasta por frente, índice roteando, leitura só da frente afetada.
- **Sincronizar tudo sempre:** gasto e ruído sem benefício; correção: script com hash, lote, só o que mudou, falha acordando o agente.

## Perguntas frequentes

**Isso não é só uma pasta de notas?** Não: nota solta não roteia, não tem portão antes da escrita, não registra antes da entrega nem mede benefício. A diferença é o mecanismo de uso, não o formato do arquivo.

**Serve para quem trabalha sozinho, sem equipe?** Serve principalmente para continuar o próprio trabalho entre sessões e trocar de agente sem reconstruir contexto; sucessão por outra pessoa é benefício secundário.

**Quanto contexto ler por tarefa?** Índice, ficha da frente, skill indicada e fonte viva. Carregar outras frentes é defeito de roteamento e entra na medição como rota errada ou leitura excessiva.

## Alternativas descartadas

Alternativas descartadas: memória só na conversa (some com a sessão e não audita); ferramenta de gestão como memória principal (boa para fila e visão, ruim para regra e sucessão); repositório público como contexto (vitrine sanitizada não pode guardar estado real); pasta única sem índice (vira gaveta). A escolha é pasta por frente com índice roteador porque rotear certo é o que economiza leitura, token e erro ao mesmo tempo.
