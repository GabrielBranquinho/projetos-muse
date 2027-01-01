# Prompt pronto — Contexto em pastas — memória portátil do agente, com registro antes da entrega

Cole a mensagem abaixo no seu agente de IA junto do [`SKILL.md`](SKILL.md) desta pasta anexado, trocando cada placeholder `<...>` pelos seus dados. Placeholder sem resposta conhecida vira pergunta ao dono, nunca invenção.

```text
Quero aplicar o método "Contexto em pastas — memória portátil do agente, com registro antes da entrega" descrito na skill anexada.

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

Uma pessoa fictícia com três frentes — loja, estudos e casa — mantém uma pasta de contexto com índice e três fichas. Ao pedir "muda o horário da entrega de sábado", o agente abre o índice, cai na ficha da loja, lê a regra permanente "entrega de sábado só muda com aviso aos clientes já agendados" e pergunta pelos 2 agendamentos antes de mudar — em vez de mudar direto e gerar reclamação. Depois registra na ficha o que mudou, quem foi avisado e onde conferir. Um mês depois, outro agente lê a mesma ficha e continua sem perguntar tudo de novo.

## Limites deste prompt

- Pasta de contexto não é fonte viva: estado externo atual se confere no sistema vivo, e resumo defasado declarado vale mais que resumo fingido de atual.
- Estrutura sem uso real vira arquivo morto: se a ficha não é aberta antes da escrita, o método não está aplicado, por mais bonita que a pasta esteja.
- Backup de espaço não sincroniza progresso marcado dentro dele nem substitui o dado do servidor; o retrato de dados vai separado e o limite é declarado.
- Medir benefício exige registrar a linha por tarefa; sem registro, "economiza contexto" é impressão, não evidência.

O prompt não instala conector, conta nem agendamento: o que depende da sua conta continua dependendo dela, e a skill declara a alternativa sem conector para cada pré-requisito.
