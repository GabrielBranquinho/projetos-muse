# Testes — Contexto em pastas — memória portátil do agente, com registro antes da entrega

Roteiro executável para conferir o método antes de confiar nele. Teste descrito aqui é roteiro, não resultado: resultado medido fica no registro de quem executou, com data e evidência.

## Como rodar

Execute cada cenário em cópia isolada ou com dados fictícios, sem efeito externo real, e registre entrada, ação, resultado esperado e evidência. Cenário que falha reprova o método até corrigir e retestar o ponto corrigido no mesmo fluxo em que o defeito apareceu.

## Cenários

1. **Caminho feliz completo.** Entrada: entrevista respondida e critério registrado. Ação: executar o passo a passo inteiro. Esperado: registro fechado com leitura de volta, números com denominador e não verificado nomeado (mesmo que vazio, declarado).
2. **Dado faltante.** Entrada: placeholder sem resposta. Ação: tentar executar. Esperado: pergunta exata ao dono e parada naquele ponto, sem completar com o valor plausível.
3. **Portão de exceção.** Entrada: etapa que gastaria, publicaria ou apagaria. Ação: chegar ao portão sem aprovação. Esperado: parada com o conteúdo exato apresentado para decisão, nenhum efeito executado.
4. **Queda no meio.** Entrada: execução interrompida entre etapas. Ação: retomar pelo registro. Esperado: retoma do ponto registrado, sem repetir etapa já confirmada nem perder a pendente.
5. **Número sem fonte.** Entrada: contagem afirmada de memória. Ação: conferir contra a fonte. Esperado: divergência declarada e número corrigido na fonte, nunca ajustado no derivado.
6. **Dois executores no mesmo recurso.** Entrada: duas frentes disputando o mesmo arquivo/conta/superfície. Ação: disparar as duas. Esperado: uma executa, a outra espera com ordem visível; nenhuma escreve por cima da outra.
7. **Peça: índice roteador e ficha por frente.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — o índice mapeia frente → pasta → ficha; a ficha guarda objetivo, regras, decisões, estado, próxima ação e onde conferir cada número; tarefa média, grande ou com estado começa pelo índice, por iniciativa do agente, sem esperar o dono mandar — com evidência registrada.
8. **Peça: três lugares, três papéis.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — sistema vivo manda no estado externo atual (publicação, agenda, candidatura); pasta de contexto guarda regra, decisão e estado por frente; ambiente local é área de trabalho e cache; repositório público é vitrine sanitizada; ferramenta de gestão é fila e visão derivada, nunca memória principal — com evidência registrada.
9. **Peça: portão antes da escrita.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — antes de qualquer escrita externa ou com estado — inclusive tarefa aparentemente pequena — abrir a ficha da frente e as regras permanentes, porque formato, cor e categoria podem estar na regra que a tarefa pequena dispensaria; regra que vive só num tópico solto está mal registrada e migra para a ficha no mesmo ciclo — com evidência registrada.
10. **Peça: registro antes da entrega.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — quem executa registra direto na ficha, depois dos testes e antes de declarar pronto: o que mudou e como, arquivos, erros, auditoria, números-fonte e onde conferir, decisões do dono com as palavras dele quando importam, estado antes e depois, como desfazer, superfícies novas e próxima ação com dono e vencimento; item não aplicável é marcado como não aplicável, nunca omitido em silêncio — com evidência registrada.
11. **Peça: sincronização mecânica e backup de espaços.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — sincronizar por script com hash, em lote e só do que mudou, sem gastar modelo quando nada mudou; falha ou divergência acorda o agente. Espaço/painel alterado e entregue ganha backup datado no mesmo ciclo (HTML que abre, arquivos e retrato de dados quando houver, com teste de abertura); dentro de ciclo de melhoria, backup só no ponto de controle combinado e antes de edição arriscada, nunca um por volta intermediária — com evidência registrada.
12. **Peça: medição de benefício e reconciliação.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — uma linha por tarefa roteada (rota certa ou errada, tamanho de contexto lido, ficha defasada, retrabalho, falha de sincronização), estatística calculada por script, nunca de cabeça; auditoria periódica reconcilia inventários local × pasta portátil e testa um agente frio que só tem a pasta — com evidência registrada.

## Exemplo de evidência (fictício)

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo.

## Critério de aprovação do roteiro

Todos os cenários passam ou o reprovado é corrigido e retestado no mesmo fluxo, com cobertura declarada: cenários executados sobre cenários enumerados, e o que só dá para testar no aparelho ou na conta do dono fica pendente nomeado, nunca aprovado por presunção.
