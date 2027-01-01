# Testes — Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar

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
7. **Peça: coleta mecânica, agente só com novidade.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — script coleta em cadência combinada nos domínios definidos pelo dono e só acorda o agente com novidade, para não gastar modelo em varredura vazia; falha de coleta é novidade, nunca silêncio fingido de "nada novo" — com evidência registrada.
8. **Peça: pontuação com critério e janela.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — cada oportunidade recebe nota por critério declarado (impacto, esforço, janela, encaixe no que já existe) e rótulo de urgência; probabilidade nunca se apresenta como certeza, e alerta imediato só acima do limiar combinado e dentro da janela curta — o resto junta em relatório periódico — com evidência registrada.
9. **Peça: lotes pequenos com veredito.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — achados se apresentam de três em três, cada um com título, o que faz em linguagem fácil, veredito com recomendação e segurança verificada em explicação simples (pode confiar, nível de alerta leve/médio/grave); lote aprovado testa, o resto espera sem cobrar de novo — com evidência registrada.
10. **Peça: testar dentro do que já existe.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — implementar primeiro o que cabe no nicho, na marca e no planejamento atuais, como camada de qualidade dentro do estilo provado; ferramenta nova inferior à atual se descarta mesmo economizando custo, e serviço cuja gratuidade depende de lembrar de cancelar antes da cobrança não se conecta — com evidência registrada.
11. **Peça: segurança antes de executar terceiro.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — código de terceiro não executa direto: alerta de segurança é sinal, não prova nem descarte automático; lê-se o código sem executar, confere-se reputação da fonte e licença, e o veredito separa segurança, licença e utilidade — limpo não significa adotado, gratuito para baixar não significa livre para monetizar — com evidência registrada.
12. **Peça: validação antes de virar método.** Entrada: situação fictícia que exercita só esta peça. Ação: aplicar como descrito na skill. Esperado: comportamento observável conforme o mecanismo — rodar o radar por período de validação combinado antes de publicar o método, compilando o que deu e o que não deu resultado com prova comparativa; formato ou teste sem resultado depois do número combinado de testes é encerrado com o medido registrado, não defendido por apego — com evidência registrada.

## Exemplo de evidência (fictício)

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal.

## Critério de aprovação do roteiro

Todos os cenários passam ou o reprovado é corrigido e retestado no mesmo fluxo, com cobertura declarada: cenários executados sobre cenários enumerados, e o que só dá para testar no aparelho ou na conta do dono fica pendente nomeado, nunca aprovado por presunção.
