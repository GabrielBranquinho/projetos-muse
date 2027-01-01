---
name: contexto-em-pastas
description: Organiza o contexto do agente em pastas por frente de trabalho com índice roteador, ficha por frente, fonte viva separada da vitrine, registro antes da entrega, sincronização mecânica por hash, backup de espaços e medição de benefício.
---

# Contexto em pastas — memória portátil do agente, com registro antes da entrega — SKILL

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação antes de começar e nunca presumir os dados do autor original.

## O que é, em linguagem simples

É dar ao agente uma memória que não mora na cabeça dele nem numa conversa só: uma pasta de contexto organizada por frente de trabalho (emprego, finanças, projetos, estudos), com um índice que diz onde está cada coisa e uma ficha por frente com regras, decisões e estado. Tarefa nova começa pelo índice, abre só a ficha da frente afetada e a fonte viva — não carrega o mundo inteiro nem chuta o que já foi decidido. E toda entrega é registrada na ficha antes de ser declarada pronta, para o próximo agente (ou você daqui a um mês) continuar sem reconstruir tudo.

## Quando usar e quando não usar

Use quando o problema descrito acima é real no seu trabalho e você quer o método com portões, registro e limite declarado. Não use como promessa de resultado, não use para pular aprovação de gasto, publicação ou ação em nome de outra pessoa, e não use com dado factual faltante completado pelo valor plausível: campo sem resposta vira pergunta exata ao dono.

## Entrevista de adaptação (antes de começar)

1. Quais são as suas frentes de trabalho contínuas (uma pasta para cada uma)?
2. Onde a pasta de contexto mora (nuvem, repositório privado) e quem mais precisa continuar o trabalho a partir dela?
3. Quais pastas são pessoais e intocadas sem autorização explícita?
4. Quais regras permanentes valem para toda escrita externa (formato, categoria, aprovação)?
5. Com que cadência a sincronização e a reconciliação rodam, e quem é avisado em falha?

Registre as respostas em uma ficha de configuração e confirme com o dono antes da primeira execução. Placeholder sem resposta conhecida fica vazio e vira pergunta quando necessário, nunca invenção.

## O mecanismo, peça por peça

- **índice roteador e ficha por frente:** o índice mapeia frente → pasta → ficha; a ficha guarda objetivo, regras, decisões, estado, próxima ação e onde conferir cada número; tarefa média, grande ou com estado começa pelo índice, por iniciativa do agente, sem esperar o dono mandar.
- **três lugares, três papéis:** sistema vivo manda no estado externo atual (publicação, agenda, candidatura); pasta de contexto guarda regra, decisão e estado por frente; ambiente local é área de trabalho e cache; repositório público é vitrine sanitizada; ferramenta de gestão é fila e visão derivada, nunca memória principal.
- **portão antes da escrita:** antes de qualquer escrita externa ou com estado — inclusive tarefa aparentemente pequena — abrir a ficha da frente e as regras permanentes, porque formato, cor e categoria podem estar na regra que a tarefa pequena dispensaria; regra que vive só num tópico solto está mal registrada e migra para a ficha no mesmo ciclo.
- **registro antes da entrega:** quem executa registra direto na ficha, depois dos testes e antes de declarar pronto: o que mudou e como, arquivos, erros, auditoria, números-fonte e onde conferir, decisões do dono com as palavras dele quando importam, estado antes e depois, como desfazer, superfícies novas e próxima ação com dono e vencimento; item não aplicável é marcado como não aplicável, nunca omitido em silêncio.
- **sincronização mecânica e backup de espaços:** sincronizar por script com hash, em lote e só do que mudou, sem gastar modelo quando nada mudou; falha ou divergência acorda o agente. Espaço/painel alterado e entregue ganha backup datado no mesmo ciclo (HTML que abre, arquivos e retrato de dados quando houver, com teste de abertura); dentro de ciclo de melhoria, backup só no ponto de controle combinado e antes de edição arriscada, nunca um por volta intermediária.
- **medição de benefício e reconciliação:** uma linha por tarefa roteada (rota certa ou errada, tamanho de contexto lido, ficha defasada, retrabalho, falha de sincronização), estatística calculada por script, nunca de cabeça; auditoria periódica reconcilia inventários local × pasta portátil e testa um agente frio que só tem a pasta.

## Como usar, passo a passo

1. Criar o índice roteador e uma ficha por frente, com nome explícito que diz o que a coisa é sem precisar abrir.
2. Separar os papéis: fonte viva, pasta de contexto, cache local, vitrine pública e fila de gestão — e escrever essa separação no índice.
3. Antes de escrever fora ou mudar estado, abrir índice, ficha da frente e regras permanentes; só então executar.
4. Registrar o delta na ficha no mesmo ciclo, antes de declarar pronto, com números-fonte e onde conferir.
5. Sincronizar por script com hash só o que mudou e conferir o envio por leitura de volta (contagem e nome).
6. Medir benefício por tarefa roteada e reconciliar inventários na auditoria periódica, declarando divergência em vez de resolver por chute.

## Portões de aprovação

- Segredo, credencial e dado pessoal sensível nunca entram na pasta de contexto; pasta pessoal declarada intocada não se toca sem autorização explícita.
- Material produzido sobe organizado por tipo na pasta da frente, no mesmo ciclo, com índice na ficha; iteração e duplicata de conferência não sobem.
- Sincronização pendente não é estado normal: se acontecer, declara-se na entrega com data e hora das retentativas até confirmar.
- Ficha defasada ou divergente da fonte viva se declara e reconcilia; nunca se resolve por chute.

Gastar qualquer valor, decisão comercial ou sensível, publicar em nome do dono e apagar dados são sempre decisão do dono, com o conteúdo exato na frente. "PARAR TUDO" suspende execuções e agendamentos.

## Exemplo preenchido (fictício)

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo. Todos os nomes e valores do exemplo são inventados para mostrar o método funcionando; não são dados de ninguém, e biografia real disfarçada de exemplo reprova.

## Configuração de exemplo (placeholders)

Ver [`CONFIG.example.yaml`](CONFIG.example.yaml) ao lado desta skill: cada chave comentada diz o que recebe e o que acontece se errar. Configuração real, com dado seu, fica fora de repositório público.

## Template embutido

O registro de cada execução usa [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com exemplo preenchido fictício. Registro é evidência: sem ele, o que aconteceu é memória, e memória não audita.

## Critério de pronto e evidência

Pronto é: critério registrado antes, execução com leitura de volta na fonte, portões respeitados, registro atualizado no mesmo ciclo e limites declarados com o não verificado nomeado. A conferência item a item está em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e o roteiro executável em [`TESTES.md`](TESTES.md). Medir por período: tarefas roteadas sobre tarefas com estado (denominador), rota certa/errada, tamanho médio de contexto lido por tarefa, fichas defasadas achadas, retrabalhos por falta de contexto e falhas de sincronização. A estatística sai por script das linhas registradas; benefício que não aparece no número se declara e o desenho se ajusta.

## Limites honestos

- Pasta de contexto não é fonte viva: estado externo atual se confere no sistema vivo, e resumo defasado declarado vale mais que resumo fingido de atual.
- Estrutura sem uso real vira arquivo morto: se a ficha não é aberta antes da escrita, o método não está aplicado, por mais bonita que a pasta esteja.
- Backup de espaço não sincroniza progresso marcado dentro dele nem substitui o dado do servidor; o retrato de dados vai separado e o limite é declarado.
- Medir benefício exige registrar a linha por tarefa; sem registro, "economiza contexto" é impressão, não evidência.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md).

## Privacidade

Dado pessoal, credencial, documento e registro real de operação ficam fora de arquivo público: exemplo é fictício e declarado, configuração é placeholder, documento só aparece mascarado com X. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 015 organiza conversas por frente; o 018 organiza projeto grande em checklist autorizado; este 027 é a memória portátil que sustenta os dois — onde a regra mora para ser lida antes da ação. O 007 coordena o agente; o 027 guarda o que ele precisa lembrar entre sessões e entre agentes.

## Erros comuns e bloqueios

- **Ficha que ninguém abre:** estrutura bonita sem portão de leitura vira arquivo morto; correção: tarefa com estado começa pelo índice por iniciativa do agente, e a medição registra rota certa ou errada.
- **Resumo tratado como fonte viva:** estado externo muda e a ficha envelhece; correção: ficha guarda regra e onde conferir, estado atual se lê no sistema vivo, divergência se declara.
- **Registro depois da entrega:** de memória, o registro nasce errado; correção: registrar antes de declarar pronto, no mesmo ciclo, com números-fonte.
- **Tudo numa ficha só:** frente misturada carrega contexto alheio e vaza regra entre assuntos; correção: uma pasta por frente, índice roteando, leitura só da frente afetada.
- **Sincronizar tudo sempre:** gasto e ruído sem benefício; correção: script com hash, lote, só o que mudou, falha acordando o agente.

Bloqueio de fonte, conta ou plataforma para só aquela parte da execução, com o fato registrado e a conduta declarada; tentativa repetida em loop contra bloqueio é defeito, não persistência.

## Perguntas frequentes

**Isso não é só uma pasta de notas?** Não: nota solta não roteia, não tem portão antes da escrita, não registra antes da entrega nem mede benefício. A diferença é o mecanismo de uso, não o formato do arquivo.

**Serve para quem trabalha sozinho, sem equipe?** Serve principalmente para continuar o próprio trabalho entre sessões e trocar de agente sem reconstruir contexto; sucessão por outra pessoa é benefício secundário.

**Quanto contexto ler por tarefa?** Índice, ficha da frente, skill indicada e fonte viva. Carregar outras frentes é defeito de roteamento e entra na medição como rota errada ou leitura excessiva.

## Alternativas descartadas e por quê

Alternativas descartadas: memória só na conversa (some com a sessão e não audita); ferramenta de gestão como memória principal (boa para fila e visão, ruim para regra e sucessão); repositório público como contexto (vitrine sanitizada não pode guardar estado real); pasta única sem índice (vira gaveta). A escolha é pasta por frente com índice roteador porque rotear certo é o que economiza leitura, token e erro ao mesmo tempo.
