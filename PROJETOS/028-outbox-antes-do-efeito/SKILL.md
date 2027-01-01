---
name: outbox-antes-do-efeito
description: Registra a intenção com chave única antes de qualquer efeito externo (publicar, candidatar, enviar), confirma depois e recupera queda lendo a superfície real, com estados pendente, executando, confirmado, incerto e falhou.
---

# Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder — SKILL

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação antes de começar e nunca presumir os dados do autor original.

## O que é, em linguagem simples

Toda automação que faz algo no mundo — publica um post, envia uma candidatura, manda uma mensagem — tem um ponto cego: se o processo cai depois do efeito e antes de anotar que fez, ninguém sabe se aconteceu. Repetir pode duplicar; não repetir pode perder. O outbox (caixa de saída) fecha esse buraco com um registro antes do efeito: primeiro anota a intenção com uma chave única, depois executa, depois confirma. Se cair no meio, o registro diz onde a linha parou, e a recuperação pergunta ao mundo real — o post existe lá? — em vez de chutar.

## Quando usar e quando não usar

Use quando o problema descrito acima é real no seu trabalho e você quer o método com portões, registro e limite declarado. Não use como promessa de resultado, não use para pular aprovação de gasto, publicação ou ação em nome de outra pessoa, e não use com dado factual faltante completado pelo valor plausível: campo sem resposta vira pergunta exata ao dono.

## Entrevista de adaptação (antes de começar)

1. Quais efeitos externos a sua automação produz (publicar, candidatar, enviar, comentar, seguir)?
2. Para cada efeito, dá para ler a superfície depois e verificar se aconteceu? Como?
3. O que é pior para você em cada frente: duplicar ou perder? (Isso define a conduta do INCERTO.)
4. Quantas tentativas antes de FALHOU, e quem examina a caixa de mortos?
5. Qual frente entra primeiro no piloto, com leitura de verificação confiável?

Registre as respostas em uma ficha de configuração e confirme com o dono antes da primeira execução. Placeholder sem resposta conhecida fica vazio e vira pergunta quando necessário, nunca invenção.

## O mecanismo, peça por peça

- **intenção registrada antes do efeito:** a linha vira: decidir → registrar intenção com chave única → efeito externo → confirmar resultado com a mesma chave; queda em qualquer ponto deixa estado legível, não mistério.
- **cinco estados, cada um com conduta:** PENDENTE (seguro executar), EXECUTANDO (alguém reivindicou; se morreu, recuperação decide), CONFIRMADO (nunca repetir), INCERTO (não deu para saber; não repetir sozinho, fica visível para decisão) e FALHOU (erro definitivo ou tentativas estouradas, com motivo guardado — caixa de mortos se examina, não se descarta).
- **chave de idempotência pelo conteúdo:** a chave nasce do conteúdo da intenção (frente + ação + alvo + conteúdo, via hash): registrar a mesma intenção duas vezes gera a mesma chave e um registro só; duplicar o pedido não duplica o efeito. Repetir de propósito exige conteúdo diferente (data, identificador da rodada).
- **reivindicação exclusiva:** só executa quem conseguir trocar PENDENTE → EXECUTANDO de forma atômica; dois executores ao mesmo tempo, um ganha e o outro vê zero linhas alteradas e para. Reivindicar a partir de INCERTO ou FALHOU no caminho normal é proibido — foi exatamente esse o defeito que uma auditoria separada provou duplicando efeito em piloto.
- **recuperação que pergunta ao mundo:** intenção presa em EXECUTANDO não se resolve chutando: o verificador lê a superfície real (o comentário existe lá?). Sim → confirma sem repetir. Não → volta para PENDENTE. Não sei → INCERTO, aguarda decisão. Falha de leitura nunca vira "tudo bem" por omissão.
- **piloto em espelho antes de produção:** aprender e provar numa cópia isolada com efeito externo desligado — o "publicar" escreve num arquivo local que faz o papel da plataforma — com cenários de queda de verdade, e só promover uma frente por vez, com caminho de volta: desligar é parar de registrar e arquivar o banco como registro do período.

## Como usar, passo a passo

1. Mapear cada linha que termina em efeito externo e perguntar: "se cair depois do efeito e antes de anotar, como eu sei o que aconteceu?" Resposta "não sei" marca onde falta outbox.
2. Criar o registro de intenções (um banco local simples basta) com chave única, estado, tentativas, motivo e carimbo de tempo.
3. Antes do efeito, registrar a intenção; reivindicar PENDENTE → EXECUTANDO atomicamente; executar; confirmar com a mesma chave.
4. No início de cada passagem da rotina, rodar a recuperação: EXECUTANDO preso vira decisão pela leitura da superfície; INCERTO acorda o agente com o fato, nunca repete sozinho.
5. Provar em espelho com quedas reais de processo nos pontos de falha antes de ligar em produção, uma frente por vez.
6. Observar o período combinado sem INCERTO sem explicação e sem duplicação; só então espalhar para a próxima frente.

## Portões de aprovação

- INCERTO nunca repete sozinho e nunca some: fica visível até decisão com evidência.
- Confirmar e falhar conferem se a atualização pegou a linha esperada; retorno não conferido é defeito.
- Efeito que não dá para verificar lendo a superfície cai em INCERTO por desenho — o outbox impede repetição cega, não inventa certeza.
- Promoção para produção é uma frente por vez, com auditoria separada do piloto e caminho de volta escrito antes.

Gastar qualquer valor, decisão comercial ou sensível, publicar em nome do dono e apagar dados são sempre decisão do dono, com o conteúdo exato na frente. "PARAR TUDO" suspende execuções e agendamentos.

## Exemplo preenchido (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado. Todos os nomes e valores do exemplo são inventados para mostrar o método funcionando; não são dados de ninguém, e biografia real disfarçada de exemplo reprova.

## Configuração de exemplo (placeholders)

Ver [`CONFIG.example.yaml`](CONFIG.example.yaml) ao lado desta skill: cada chave comentada diz o que recebe e o que acontece se errar. Configuração real, com dado seu, fica fora de repositório público.

## Template embutido

O registro de cada execução usa [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com exemplo preenchido fictício. Registro é evidência: sem ele, o que aconteceu é memória, e memória não audita.

## Critério de pronto e evidência

Pronto é: critério registrado antes, execução com leitura de volta na fonte, portões respeitados, registro atualizado no mesmo ciclo e limites declarados com o não verificado nomeado. A conferência item a item está em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e o roteiro executável em [`TESTES.md`](TESTES.md). Medir por frente e período: intenções registradas (denominador), confirmadas, incertas abertas e idade delas, falhas com motivo, duplicações detectadas (meta zero) e recuperações que confirmaram sem repetir. Piloto em espelho de referência: 9 de 9 cenários de queda passaram em 23/12/2026, incluindo queda entre efeito e confirmação sem duplicar e o cenário de defeito achado por auditoria separada e corrigido no mesmo ciclo — número agregado e datado, sem dado de operação.

## Limites honestos

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md).

## Privacidade

Dado pessoal, credencial, documento e registro real de operação ficam fora de arquivo público: exemplo é fictício e declarado, configuração é placeholder, documento só aparece mascarado com X. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 019 vigia estado e acorda o agente; o 020 põe script na frente coletando; este 028 protege o ponto exato em que a automação toca o mundo. O 018 executa item autorizado; o 028 garante que executar duas vezes não vira efeito duas vezes.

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
