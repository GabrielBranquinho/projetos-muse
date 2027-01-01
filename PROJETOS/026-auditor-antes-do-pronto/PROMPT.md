# Prompt pronto — Auditor antes do pronto — quem faz não declara pronto sozinho

Cole a mensagem abaixo no seu agente de IA junto do [`SKILL.md`](SKILL.md) desta pasta anexado, trocando cada placeholder `<...>` pelos seus dados. Placeholder sem resposta conhecida vira pergunta ao dono, nunca invenção.

```text
Quero aplicar o método "Auditor antes do pronto — quem faz não declara pronto sozinho" descrito na skill anexada.

Meu objetivo: <OBJETIVO EM UMA FRASE, COM O RESULTADO QUE EU QUERO VER>
Meu contexto: <QUEM SOU, O QUE JÁ EXISTE, QUAIS FERRAMENTAS E CONTAS TENHO>
Meus limites: <O QUE NUNCA FAZER SEM MINHA APROVAÇÃO EXATA — GASTAR, PUBLICAR, ENVIAR EM MEU NOME, APAGAR>
Critério de pronto: <COMO EU CONFIRMO QUE FICOU PRONTO, COM NÚMERO E FONTE QUANDO HOUVER CONTAGEM>
Canal de aviso: <ONDE VOCÊ ME AVISA E O QUE MERECE AVISO IMEDIATO>

Antes de executar qualquer coisa:
1. Faça a entrevista de adaptação da skill, uma pergunta por vez quando a resposta mudar o desenho.
2. Registre minhas respostas numa ficha de configuração e confirme comigo.
3. Declare o que você não consegue verificar com o acesso que tem, sem fingir cobertura.

Durante a execução:
- Siga o passo a passo e os portões da skill, um recurso por vez.
- Número, contagem e status só a partir da fonte conferida por leitura real; sem conferência, declare "não conferido".
- Registre cada etapa no modelo de registro da skill, no mesmo ciclo, antes de declarar pronto.
- Erro ou bloqueio: pare naquele ponto, registre o fato e me avise com a evidência, sem repetir em loop.

Ao fechar:
- Faça a leitura de volta na fonte e me entregue o registro, o critério conferido item a item e o que ficou não verificado nomeado.
- Não declare pronto o que não foi conferido; pendência declarada vale mais que pronto fingido.
```

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende bolo por encomenda pede ao agente uma página de pedidos. O executor entrega e lê o código: "funciona". O auditor separado abre a página no celular, tenta enviar pedido com telefone vazio (a página aceita — defeito), troca de sabor no meio e o preço não atualiza (defeito), recarrega e o carrinho some sem aviso (defeito). Veredito: reprovado, 3 defeitos nomeados, cobertura de 9 controles testados de 9 enumerados. Corrigidos os três, o auditor retesta exatamente esses três caminhos e aprova. Sem o auditor, a página iria ao ar aceitando pedido sem telefone — o erro mais caro justamente no primeiro uso real.

## Limites deste prompt

- Auditoria não prova ausência de erro: prova que os caminhos enumerados foram testados naquela data; caminho não enumerado continua risco declarado.
- Auditor que recebe a conclusão do executor como premissa tende a confirmar; por isso ele recebe critério e evidência, não veredito.
- Teste físico em ambiente de auditoria não prova o aparelho real do dono: instalação, gesto, áudio e permissão do sistema ficam pendentes declarados.
- Profundidade proporcional não é desculpa para zero: item pequeno com auditoria zero é o padrão que deixa passar o erro bobo e caro.

O prompt não instala conector, conta nem agendamento: o que depende da sua conta continua dependendo dela, e a skill declara a alternativa sem conector para cada pré-requisito.
