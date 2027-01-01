# Prompt pronto — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

Cole a mensagem abaixo no seu agente de IA junto do [`SKILL.md`](SKILL.md) desta pasta anexado, trocando cada placeholder `<...>` pelos seus dados. Placeholder sem resposta conhecida vira pergunta ao dono, nunca invenção.

```text
Quero aplicar o método "Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder" descrito na skill anexada.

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

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## Limites deste prompt

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.

O prompt não instala conector, conta nem agendamento: o que depende da sua conta continua dependendo dela, e a skill declara a alternativa sem conector para cada pré-requisito.
