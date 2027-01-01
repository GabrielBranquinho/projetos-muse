# Workflow — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

## Para que serve este arquivo, em linguagem simples

Este arquivo mostra a ordem em que as coisas acontecem, do pedido até o registro fechado, para você conferir o fluxo inteiro antes da primeira execução e saber onde cada portão para o processo. A regra completa está no [`SKILL.md`](SKILL.md); aqui é o mapa do caminho.

Toda automação que faz algo no mundo — publica um post, envia uma candidatura, manda uma mensagem — tem um ponto cego: se o processo cai depois do efeito e antes de anotar que fez, ninguém sabe se aconteceu. Repetir pode duplicar; não repetir pode perder. O outbox (caixa de saída) fecha esse buraco com um registro antes do efeito: primeiro anota a intenção com uma chave única, depois executa, depois confirma. Se cair no meio, o registro diz onde a linha parou, e a recuperação pergunta ao mundo real — o post existe lá? — em vez de chutar.

## Antes de começar: o que precisa existir

- Entrevista de adaptação respondida e confirmada (perguntas no [`SKILL.md`](SKILL.md)).
- Configuração sua a partir do [`CONFIG.example.yaml`](CONFIG.example.yaml), fora de repositório público.
- Critério de pronto registrado antes de executar, com denominador quando houver contagem.
- Canal de aviso e de veredito combinados; exceção permanente nomeada (gasto, comercial, sensível, apagar: decisão do dono).

## Fluxo passo a passo

1. Mapear cada linha que termina em efeito externo e perguntar: "se cair depois do efeito e antes de anotar, como eu sei o que aconteceu?" Resposta "não sei" marca onde falta outbox.
2. Criar o registro de intenções (um banco local simples basta) com chave única, estado, tentativas, motivo e carimbo de tempo.
3. Antes do efeito, registrar a intenção; reivindicar PENDENTE → EXECUTANDO atomicamente; executar; confirmar com a mesma chave.
4. No início de cada passagem da rotina, rodar a recuperação: EXECUTANDO preso vira decisão pela leitura da superfície; INCERTO acorda o agente com o fato, nunca repete sozinho.
5. Provar em espelho com quedas reais de processo nos pontos de falha antes de ligar em produção, uma frente por vez.
6. Observar o período combinado sem INCERTO sem explicação e sem duplicação; só então espalhar para a próxima frente.

Cada etapa registra o que fez antes de passar para a seguinte: estado externo atualizado no mesmo ciclo é o que permite retomar depois de queda, troca de agente ou pausa longa sem reconstruir da memória.

## Portões de aprovação (resumo)

- INCERTO nunca repete sozinho e nunca some: fica visível até decisão com evidência.
- Confirmar e falhar conferem se a atualização pegou a linha esperada; retorno não conferido é defeito.
- Efeito que não dá para verificar lendo a superfície cai em INCERTO por desenho — o outbox impede repetição cega, não inventa certeza.
- Promoção para produção é uma frente por vez, com auditoria separada do piloto e caminho de volta escrito antes.

## Exemplo preenchido (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## Limites, com caso concreto

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.

## Critério de pronto e evidência

Fluxo fechado é: etapas executadas na ordem, portões respeitados, leitura de volta na fonte, registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) atualizado e não verificado nomeado. Medir por frente e período: intenções registradas (denominador), confirmadas, incertas abertas e idade delas, falhas com motivo, duplicações detectadas (meta zero) e recuperações que confirmaram sem repetir. Piloto em espelho de referência: 9 de 9 cenários de queda passaram em 23/12/2026, incluindo queda entre efeito e confirmação sem duplicar e o cenário de defeito achado por auditoria separada e corrigido no mesmo ciclo — número agregado e datado, sem dado de operação.

## Privacidade

Registro real, dado pessoal e credencial ficam fora de arquivo público; exemplo é fictício e declarado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Erros comuns e bloqueios

- **Registrar depois do efeito:** é o desenho antigo com nome novo; a queda entre efeito e anotação continua cega. Correção: intenção antes, confirmação depois, mesma chave.
- **Reivindicar de INCERTO:** a próxima passagem da rotina tenta de novo e duplica o que já tinha acontecido; correção: reivindicação só de PENDENTE, INCERTO só sai por decisão com evidência.
- **Chave aleatória por tentativa:** cada repetição vira intenção nova e o registro não reconhece duplicata; correção: chave nasce do conteúdo da intenção.
- **Verificador que assume sucesso:** leitura que falha virando confirmação é duplicação disfarçada de certeza; correção: não sei é INCERTO, visível, nunca confirmado.
- **Ligar em todas as frentes de uma vez:** defeito de desenho se espalha antes de aparecer; correção: piloto em espelho, uma frente por vez, observação combinada, caminho de volta escrito.

Bloqueio de fonte, conta ou plataforma para só aquela parte da execução, com o fato registrado e a conduta declarada; tentativa repetida em loop contra bloqueio é defeito, não persistência.

## Perguntas frequentes

**Preciso de banco de dados para isso?** Não necessariamente: um arquivo local com escrita atômica e troca de estado condicional basta para uma frente; o mecanismo é a ordem registro → efeito → confirmação, não a tecnologia.

**E efeito que não dá para verificar depois?** Ele cai em INCERTO quando a confirmação se perde, e a decisão é humana com a evidência disponível. O outbox impede a repetição cega; não inventa certeza onde a plataforma não deixa ler.

**Isso atrasa o efeito?** Acrescenta uma escrita local antes e uma depois. Perto do custo de duplicar candidatura, post ou mensagem em nome do dono, é o atraso mais barato do sistema.

## Alternativas descartadas e por quê

Alternativas descartadas: repetir até dar certo (duplica quando o primeiro já tinha dado); nunca repetir (perde o que não aconteceu); anotar depois com mais cuidado (cuidado não sobrevive a queda de processo); travar a rotina inteira numa execução só (não resolve queda no meio do efeito). A escolha é registrar intenção com chave de conteúdo e recuperar lendo o mundo, porque é o único desenho em que cada ponto de queda tem conduta definida antes de acontecer.
