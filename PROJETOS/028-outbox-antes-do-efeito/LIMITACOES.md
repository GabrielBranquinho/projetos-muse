# Limitações — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

Limite declarado com caso concreto vale mais que promessa ampla: é o que permite decidir onde o método serve e onde ele não serve, antes de gastar tempo ou confiança.

Toda automação que faz algo no mundo — publica um post, envia uma candidatura, manda uma mensagem — tem um ponto cego: se o processo cai depois do efeito e antes de anotar que fez, ninguém sabe se aconteceu. Repetir pode duplicar; não repetir pode perder. O outbox (caixa de saída) fecha esse buraco com um registro antes do efeito: primeiro anota a intenção com uma chave única, depois executa, depois confirma. Se cair no meio, o registro diz onde a linha parou, e a recuperação pergunta ao mundo real — o post existe lá? — em vez de chutar.

## Limites, um a um

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.

## O que o método não promete

- Não promete resultado de mercado, de plataforma ou de terceiros: organiza processo, decisão e evidência; o desfecho continua dependendo do mundo.
- Não substitui aprovação do dono em gasto, comercial, sensível, publicação em nome dele ou exclusão.
- Não transforma registro em verdade: registro errado com formato bonito continua errado, e a conferência é sempre contra a fonte.
- Não dispensa o teste no uso real do dono: piora percebida no uso reprova e reverte, mesmo com conferência técnica verde.

## Exemplo de limite em ação (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## Erros comuns que parecem limite do método

- **Registrar depois do efeito:** é o desenho antigo com nome novo; a queda entre efeito e anotação continua cega. Correção: intenção antes, confirmação depois, mesma chave.
- **Reivindicar de INCERTO:** a próxima passagem da rotina tenta de novo e duplica o que já tinha acontecido; correção: reivindicação só de PENDENTE, INCERTO só sai por decisão com evidência.
- **Chave aleatória por tentativa:** cada repetição vira intenção nova e o registro não reconhece duplicata; correção: chave nasce do conteúdo da intenção.
- **Verificador que assume sucesso:** leitura que falha virando confirmação é duplicação disfarçada de certeza; correção: não sei é INCERTO, visível, nunca confirmado.
- **Ligar em todas as frentes de uma vez:** defeito de desenho se espalha antes de aparecer; correção: piloto em espelho, uma frente por vez, observação combinada, caminho de volta escrito.

## Alternativas descartadas

Alternativas descartadas: repetir até dar certo (duplica quando o primeiro já tinha dado); nunca repetir (perde o que não aconteceu); anotar depois com mais cuidado (cuidado não sobrevive a queda de processo); travar a rotina inteira numa execução só (não resolve queda no meio do efeito). A escolha é registrar intenção com chave de conteúdo e recuperar lendo o mundo, porque é o único desenho em que cada ponto de queda tem conduta definida antes de acontecer.
