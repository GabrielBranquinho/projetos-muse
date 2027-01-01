# Testes — Auditor antes do pronto — quem faz não declara pronto sozinho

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
7. **Peça: auditoria separada de verdade.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — o auditor não executou, não ajudou a executar e recebe o item, o critério de pronto e a lista de erros anteriores que se aplicam; sem agente separado disponível, o item fica declarado "não auditado e pendente", nunca "pronto" por presunção — com evidência registrada.
8. **Peça: profundidade proporcional ao risco.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — item pequeno audita pequeno, mas nenhum item audita zero: uma mensagem confere destinatário, texto exato e fato citado; um produto interativo confere cada controle; uma publicação confere número, link e formatação como o leitor vê — com evidência registrada.
9. **Peça: teste físico como pessoa.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — em produto interativo (página, aplicativo, painel, automação com tela), enumerar abas, botões, formulários e fluxos antes de testar e executar cada um, incluindo campo vazio, resposta errada, cancelar, voltar, trocar de item no meio, recarregar e largura estreita e larga; aprovar por leitura de código ou captura de tela reprova — com evidência registrada.
10. **Peça: conferência contra erros anteriores.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — cada erro conhecido vira regra de teste permanente: número só da fonte conferida por leitura real, fato/inferência/proposta rotulados, contexto zero para leitor novo, nenhum campo fora do escopo alterado, limite real da plataforma na tela certa — com evidência registrada.
11. **Peça: cobertura declarada.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — o relatório lista o que foi testado com evidência, o que não foi testado e por quê; item que só existe no aparelho do dono (áudio real, gesto, instalação) fica pendente de teste no aparelho, nunca aprovado porque "deveria funcionar" — com evidência registrada.
12. **Peça: correção, reauditoria e regra nova.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — erro achado corrige, o ponto corrigido é reauditado no mesmo fluxo em que o defeito apareceu e a regra nova entra no mesmo ciclo no lugar que será consultado antes da próxima ação igual; conserto do executor, sozinho, não fecha o item — com evidência registrada.

## Exemplo de evidência (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## Critério de aprovação do roteiro

Todos os cenários passam ou o reprovado é corrigido e retestado no mesmo fluxo, com cobertura declarada: cenários executados sobre cenários enumerados, e o que só dá para testar no aparelho ou na conta do dono fica pendente nomeado, nunca aprovado por presunção.
