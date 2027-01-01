# 028 — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

Toda automação que faz algo no mundo — publica um post, envia uma candidatura, manda uma mensagem — tem um ponto cego: se o processo cai depois do efeito e antes de anotar que fez, ninguém sabe se aconteceu. Repetir pode duplicar; não repetir pode perder. O outbox (caixa de saída) fecha esse buraco com um registro antes do efeito: primeiro anota a intenção com uma chave única, depois executa, depois confirma. Se cair no meio, o registro diz onde a linha parou, e a recuperação pergunta ao mundo real — o post existe lá? — em vez de chutar. Dificuldade de adoção: **alta** — o método exige disciplina de registro e portão, e reprovação ou espera fazem parte normal do processo, não são falha pessoal.

- Categoria: Governança / método (Ferramentas de produtividade e análise)
- Estado: método documentado e reproduzível nesta pasta, publicado em 01/01/2027; a evidência de cada execução fica no registro de quem usa

## Como usar

1. Baixe o [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente de IA (Muse, Claude Code ou outra). Ele é autossuficiente: mecanismo, entrevista de adaptação, exemplo preenchido, portões e limites.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) trocando cada placeholder `<...>` pelos seus dados e critérios.
3. Responda à entrevista de adaptação antes da primeira execução; campo sem resposta vira pergunta, nunca invenção.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores; os comentários dizem o que cada chave recebe e o que acontece se errar.
5. Na primeira execução, confira o registro gerado contra a fonte real (leitura de volta) antes de deixar o método rodar sozinho nos ciclos seguintes.

Sem conectores, o método continua de pé com o que você fornecer (links, exportações, listas), declarando o que ficou sem verificar. Sem agendamento, cada execução é disparada por você.

## Exemplo de uso completo (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa e autossuficiente.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do início ao fim, na ordem em que acontece, com entrada e saída por etapa.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para colar na sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — variáveis comentadas, só com placeholders e padrões seguros.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de execução, com exemplo preenchido fictício.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — critério de fechamento item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — o que medir, com denominador e contas que precisam fechar.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável (entrada, ação, resultado esperado, evidência), distinto de resultado medido.
- [`LIMITACOES.md`](LIMITACOES.md) — limites do método, cada um com caso concreto e mitigação.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público e como conferir antes de publicar.
- [`TEMPLATES/outbox-modelo.py`](TEMPLATES/outbox-modelo.py) — modelo executável sanitizado do registro de intenções (somente biblioteca padrão), com os cinco estados e a recuperação; rode os cenários do [`TESTES.md`](TESTES.md) sobre ele em cópia isolada antes de ligar em qualquer frente real.

## Como funciona por dentro (técnico)

- **intenção registrada antes do efeito:** a linha vira: decidir → registrar intenção com chave única → efeito externo → confirmar resultado com a mesma chave; queda em qualquer ponto deixa estado legível, não mistério.
- **cinco estados, cada um com conduta:** PENDENTE (seguro executar), EXECUTANDO (alguém reivindicou; se morreu, recuperação decide), CONFIRMADO (nunca repetir), INCERTO (não deu para saber; não repetir sozinho, fica visível para decisão) e FALHOU (erro definitivo ou tentativas estouradas, com motivo guardado — caixa de mortos se examina, não se descarta).
- **chave de idempotência pelo conteúdo:** a chave nasce do conteúdo da intenção (frente + ação + alvo + conteúdo, via hash): registrar a mesma intenção duas vezes gera a mesma chave e um registro só; duplicar o pedido não duplica o efeito. Repetir de propósito exige conteúdo diferente (data, identificador da rodada).
- **reivindicação exclusiva:** só executa quem conseguir trocar PENDENTE → EXECUTANDO de forma atômica; dois executores ao mesmo tempo, um ganha e o outro vê zero linhas alteradas e para. Reivindicar a partir de INCERTO ou FALHOU no caminho normal é proibido — foi exatamente esse o defeito que uma auditoria separada provou duplicando efeito em piloto.
- **recuperação que pergunta ao mundo:** intenção presa em EXECUTANDO não se resolve chutando: o verificador lê a superfície real (o comentário existe lá?). Sim → confirma sem repetir. Não → volta para PENDENTE. Não sei → INCERTO, aguarda decisão. Falha de leitura nunca vira "tudo bem" por omissão.
- **piloto em espelho antes de produção:** aprender e provar numa cópia isolada com efeito externo desligado — o "publicar" escreve num arquivo local que faz o papel da plataforma — com cenários de queda de verdade, e só promover uma frente por vez, com caminho de volta: desligar é parar de registrar e arquivar o banco como registro do período.

## Limites principais

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.

## Critério de pronto e evidência

Uma execução está pronta quando o critério registrado antes foi conferido na fonte, os portões foram respeitados, o registro foi atualizado no mesmo ciclo e o não verificado está nomeado. Medir por frente e período: intenções registradas (denominador), confirmadas, incertas abertas e idade delas, falhas com motivo, duplicações detectadas (meta zero) e recuperações que confirmaram sem repetir. Piloto em espelho de referência: 9 de 9 cenários de queda passaram em 23/12/2026, incluindo queda entre efeito e confirmação sem duplicar e o cenário de defeito achado por auditoria separada e corrigido no mesmo ciclo — número agregado e datado, sem dado de operação.

## Privacidade

Sua ficha real e seus registros ficam fora de qualquer repositório público. Nunca entram em registro compartilhável: documento, telefone, endereço completo, credencial ou dado de contato de terceiro. Senha só pelo cofre do ambiente ou digitada por você. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 019 vigia estado e acorda o agente; o 020 põe script na frente coletando; este 028 protege o ponto exato em que a automação toca o mundo. O 018 executa item autorizado; o 028 garante que executar duas vezes não vira efeito duas vezes.

## Erros comuns

- **Registrar depois do efeito:** é o desenho antigo com nome novo; a queda entre efeito e anotação continua cega. Correção: intenção antes, confirmação depois, mesma chave.
- **Reivindicar de INCERTO:** a próxima passagem da rotina tenta de novo e duplica o que já tinha acontecido; correção: reivindicação só de PENDENTE, INCERTO só sai por decisão com evidência.
- **Chave aleatória por tentativa:** cada repetição vira intenção nova e o registro não reconhece duplicata; correção: chave nasce do conteúdo da intenção.
- **Verificador que assume sucesso:** leitura que falha virando confirmação é duplicação disfarçada de certeza; correção: não sei é INCERTO, visível, nunca confirmado.
- **Ligar em todas as frentes de uma vez:** defeito de desenho se espalha antes de aparecer; correção: piloto em espelho, uma frente por vez, observação combinada, caminho de volta escrito.

## Perguntas frequentes

**Preciso de banco de dados para isso?** Não necessariamente: um arquivo local com escrita atômica e troca de estado condicional basta para uma frente; o mecanismo é a ordem registro → efeito → confirmação, não a tecnologia.

**E efeito que não dá para verificar depois?** Ele cai em INCERTO quando a confirmação se perde, e a decisão é humana com a evidência disponível. O outbox impede a repetição cega; não inventa certeza onde a plataforma não deixa ler.

**Isso atrasa o efeito?** Acrescenta uma escrita local antes e uma depois. Perto do custo de duplicar candidatura, post ou mensagem em nome do dono, é o atraso mais barato do sistema.

## Alternativas descartadas

Alternativas descartadas: repetir até dar certo (duplica quando o primeiro já tinha dado); nunca repetir (perde o que não aconteceu); anotar depois com mais cuidado (cuidado não sobrevive a queda de processo); travar a rotina inteira numa execução só (não resolve queda no meio do efeito). A escolha é registrar intenção com chave de conteúdo e recuperar lendo o mundo, porque é o único desenho em que cada ponto de queda tem conduta definida antes de acontecer.
