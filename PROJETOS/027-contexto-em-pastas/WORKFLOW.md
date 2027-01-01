# Workflow — Contexto em pastas — memória portátil do agente, com registro antes da entrega

## Para que serve este arquivo, em linguagem simples

Este arquivo mostra a ordem em que as coisas acontecem, do pedido até o registro fechado, para você conferir o fluxo inteiro antes da primeira execução e saber onde cada portão para o processo. A regra completa está no [`SKILL.md`](SKILL.md); aqui é o mapa do caminho.

É dar ao agente uma memória que não mora na cabeça dele nem numa conversa só: uma pasta de contexto organizada por frente de trabalho (emprego, finanças, projetos, estudos), com um índice que diz onde está cada coisa e uma ficha por frente com regras, decisões e estado. Tarefa nova começa pelo índice, abre só a ficha da frente afetada e a fonte viva — não carrega o mundo inteiro nem chuta o que já foi decidido. E toda entrega é registrada na ficha antes de ser declarada pronta, para o próximo agente (ou você daqui a um mês) continuar sem reconstruir tudo.

## Antes de começar: o que precisa existir

- Entrevista de adaptação respondida e confirmada (perguntas no [`SKILL.md`](SKILL.md)).
- Configuração sua a partir do [`CONFIG.example.yaml`](CONFIG.example.yaml), fora de repositório público.
- Critério de pronto registrado antes de executar, com denominador quando houver contagem.
- Canal de aviso e de veredito combinados; exceção permanente nomeada (gasto, comercial, sensível, apagar: decisão do dono).

## Fluxo passo a passo

1. Criar o índice roteador e uma ficha por frente, com nome explícito que diz o que a coisa é sem precisar abrir.
2. Separar os papéis: fonte viva, pasta de contexto, cache local, vitrine pública e fila de gestão — e escrever essa separação no índice.
3. Antes de escrever fora ou mudar estado, abrir índice, ficha da frente e regras permanentes; só então executar.
4. Registrar o delta na ficha no mesmo ciclo, antes de declarar pronto, com números-fonte e onde conferir.
5. Sincronizar por script com hash só o que mudou e conferir o envio por leitura de volta (contagem e nome).
6. Medir benefício por tarefa roteada e reconciliar inventários na auditoria periódica, declarando divergência em vez de resolver por chute.

Cada etapa registra o que fez antes de passar para a seguinte: estado externo atualizado no mesmo ciclo é o que permite retomar depois de queda, troca de agente ou pausa longa sem reconstruir da memória.

## Portões de aprovação (resumo)

- Segredo, credencial e dado pessoal sensível nunca entram na pasta de contexto; pasta pessoal declarada intocada não se toca sem autorização explícita.
- Material produzido sobe organizado por tipo na pasta da frente, no mesmo ciclo, com índice na ficha; iteração e duplicata de conferência não sobem.
- Sincronização pendente não é estado normal: se acontecer, declara-se na entrega com data e hora das retentativas até confirmar.
- Ficha defasada ou divergente da fonte viva se declara e reconcilia; nunca se resolve por chute.

## Exemplo preenchido (fictício)

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo.

## Limites, com caso concreto

- Pasta de contexto não é fonte viva: estado externo atual se confere no sistema vivo, e resumo defasado declarado vale mais que resumo fingido de atual.
- Estrutura sem uso real vira arquivo morto: se a ficha não é aberta antes da escrita, o método não está aplicado, por mais bonita que a pasta esteja.
- Backup de espaço não sincroniza progresso marcado dentro dele nem substitui o dado do servidor; o retrato de dados vai separado e o limite é declarado.
- Medir benefício exige registrar a linha por tarefa; sem registro, "economiza contexto" é impressão, não evidência.

## Critério de pronto e evidência

Fluxo fechado é: etapas executadas na ordem, portões respeitados, leitura de volta na fonte, registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) atualizado e não verificado nomeado. Medir por período: tarefas roteadas sobre tarefas com estado (denominador), rota certa/errada, tamanho médio de contexto lido por tarefa, fichas defasadas achadas, retrabalhos por falta de contexto e falhas de sincronização. A estatística sai por script das linhas registradas; benefício que não aparece no número se declara e o desenho se ajusta.

## Privacidade

Registro real, dado pessoal e credencial ficam fora de arquivo público; exemplo é fictício e declarado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).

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
