# Testes — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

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
7. **Peça: intenção registrada antes do efeito.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — a linha vira: decidir → registrar intenção com chave única → efeito externo → confirmar resultado com a mesma chave; queda em qualquer ponto deixa estado legível, não mistério — com evidência registrada.
8. **Peça: cinco estados, cada um com conduta.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — PENDENTE (seguro executar), EXECUTANDO (alguém reivindicou; se morreu, recuperação decide), CONFIRMADO (nunca repetir), INCERTO (não deu para saber; não repetir sozinho, fica visível para decisão) e FALHOU (erro definitivo ou tentativas estouradas, com motivo guardado — caixa de mortos se examina, não se descarta) — com evidência registrada.
9. **Peça: chave de idempotência pelo conteúdo.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — a chave nasce do conteúdo da intenção (frente + ação + alvo + conteúdo, via hash): registrar a mesma intenção duas vezes gera a mesma chave e um registro só; duplicar o pedido não duplica o efeito. Repetir de propósito exige conteúdo diferente (data, identificador da rodada) — com evidência registrada.
10. **Peça: reivindicação exclusiva.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — só executa quem conseguir trocar PENDENTE → EXECUTANDO de forma atômica; dois executores ao mesmo tempo, um ganha e o outro vê zero linhas alteradas e para. Reivindicar a partir de INCERTO ou FALHOU no caminho normal é proibido — foi exatamente esse o defeito que uma auditoria separada provou duplicando efeito em piloto — com evidência registrada.
11. **Peça: recuperação que pergunta ao mundo.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — intenção presa em EXECUTANDO não se resolve chutando: o verificador lê a superfície real (o comentário existe lá?). Sim → confirma sem repetir. Não → volta para PENDENTE. Não sei → INCERTO, aguarda decisão. Falha de leitura nunca vira "tudo bem" por omissão — com evidência registrada.
12. **Peça: piloto em espelho antes de produção.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — aprender e provar numa cópia isolada com efeito externo desligado — o "publicar" escreve num arquivo local que faz o papel da plataforma — com cenários de queda de verdade, e só promover uma frente por vez, com caminho de volta: desligar é parar de registrar e arquivar o banco como registro do período — com evidência registrada.

## Exemplo de evidência (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## Critério de aprovação do roteiro

Todos os cenários passam ou o reprovado é corrigido e retestado no mesmo fluxo, com cobertura declarada: cenários executados sobre cenários enumerados, e o que só dá para testar no aparelho ou na conta do dono fica pendente nomeado, nunca aprovado por presunção.
