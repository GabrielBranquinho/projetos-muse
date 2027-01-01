# 005 — Instagram, YouTube e TikTok automático — marca de conteúdo sem aparecer na câmera

Manter uma marca de conteúdo sem aparecer na câmera parece simples até a operação começar: todo dia precisa de ideia, roteiro, vídeo produzido, legenda, capa, publicação no horário em três plataformas, resposta a comentário e análise do que funcionou em cada uma — e qualquer elo esquecido vira dia sem post, post publicado com defeito que ninguém conferiu, ou conta suspensa por publicar pela rota errada.

Este projeto é o método de operação dessa marca com um agente de IA, com **publicação cruzada em Instagram, YouTube Shorts e TikTok**: engenharia reversa de vídeos de referência para extrair regras de edição, produção com QA técnico e editorial, **um pacote exato aprovado cobrindo as três plataformas** (vídeo, capa, legenda, primeiro comentário do dono, contas e rotas), publicação só por rota oficial — conector oficial ou aplicativo do dono, nunca navegador automatizado onde isso já suspendeu conta — e **medição por plataforma em 24 horas e 7 dias** antes do próximo vídeo. Serve para quem quer constância de conteúdo sem aparecer e sem entregar a conta a uma automação que publica sozinha. Meta grande de seguidores ou receita, se existir, é ambição a validar com conteúdo — nunca previsão.

- Categoria: conteúdo / redes sociais
- Dificuldade: alta (produção com aprovação, publicação cruzada em três plataformas e análise por plataforma)
- Estado: método documentado e reproduzível nesta pasta; métrica inicial pequena é amostra insuficiente para julgar formato, e o método manda declarar isso

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, configuração com placeholders, passo a passo, portões, modelo do pacote de publicação e exemplo preenchido.
2. Responda à entrevista: tema e posicionamento (o que você domina de verdade e o que nunca afirma sem prova), aparece na câmera ou não, voz, frequência e horários, **contas exatas e rota oficial em cada plataforma** (Instagram, YouTube Shorts, TikTok), quem aprova o pacote, tetos de interação genuína, medição em 24 horas e 7 dias, referências e o que copiar é proibido, meta de longo prazo a validar.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`; contas, rotas, horários e tetos são seus, não herdados de ninguém.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o ciclo completo, da referência à medição de 7 dias.
5. Aprove ou reprove o pacote exato de cada vídeo. Uma aprovação cobre as três contas listadas no pacote; nada publica antes dela, e a publicação é só pela rota oficial de cada plataforma.
6. Leia a medição de 24 horas e de 7 dias por plataforma antes do vídeo seguinte; auditoria semanal e mensal fecha o ciclo com decisões de formato baseadas em evidência, não em média das três plataformas.

## Exemplo de uso completo (fictício)

Marca, contas, textos, links e números abaixo são inventados para mostrar o método; não são dados de nenhuma conta real. É o mesmo exemplo fictício usado em todos os arquivos desta pasta.

**Entrada.** Uma marca fictícia chamada "Horta em 30 Segundos" publica vídeo vertical diário sobre jardinagem doméstica, sem o dono na câmera, com narração gerada e rótulo de IA, em cross-post nas três plataformas. Contas fictícias: Instagram `@horta.em.30s.exemplo`, YouTube Shorts `@HortaEm30SegundosExemplo`, TikTok `@horta.em.30s.exemplo`. Produção às 16:00, publicação às 19:30, após aprovação. Rotas: Instagram pelo conector oficial; YouTube Shorts e TikTok pelo aplicativo do dono. Tetos de interação genuína: seguir até 5 contas do nicho, curtir até 10 publicações e comentar em até 5 contas do nicho, por dia e por plataforma, parando a qualquer aviso.

**O que acontece num dia.** Em 2026-02-10, a referência analisada é um vídeo fictício de cuidado com mudas; a engenharia reversa registra estrutura, ritmo de cortes, gancho, legendas e chamada para comentário, sem copiar roteiro nem identidade. O vídeo do dia, `tomate-murcho-v3.mp4` (38 segundos, 14 cortes), é produzido seguindo essas regras e passa pelo QA depois de a versão 2 ser reprovada por legenda fora da zona segura: 1080x1920, codec H.264 a 12 Mbps, áudio sem corte no meio de frase, legendas em zona segura sem sobreposição, gancho visível no primeiro quadro, nenhuma marca de terceiro, nota 8/10 com teto declarado da narração gerada. O pacote exato levado à aprovação é:

- Vídeo: `tomate-murcho-v3.mp4` (versão 3, após QA)
- Capa: `capa-tomate-murcho.png`, título "Murcho nem sempre é sede"
- Legenda exata: "Muda de tomate murcha ao meio-dia nem sempre está com sede. Em dia quente, ela pode murchar pelo calor e se recuperar no fim da tarde. Antes de regar de novo, confira a umidade da terra com o dedo. Sua muda murcha e volta, ou murcha e fica?"
- Primeiro comentário do dono, exato: "Aqui em casa o teste do dedo evitou muita rega à toa. Como você confere se a terra ainda está úmida?"
- Rótulo de IA: sim, nas três plataformas. Contas e rotas: as três listadas acima.

O dono aprova esse pacote em 2026-02-10 às 18:40 — uma aprovação cobrindo as três contas — e só então a publicação acontece às 19:30, cada plataforma pela sua rota oficial, com os três links fictícios relidos de volta e o primeiro comentário postado pelo dono nas três. No ciclo de comentários, perguntas comuns sobre rega são respondidas; um comentário no Instagram pedindo preço de muda é escalado para o dono, porque comercial não é respondido pela automação.

**Medição e resultado entregue.** Em 24 horas: Instagram 128 visualizações e 6 comentários genuínos; YouTube Shorts 342 e 11; TikTok 47 e 2 — total 517 visualizações e 19 comentários genuínos. Em 7 dias: Instagram 410 e 14; YouTube Shorts 1.260 e 38, com retenção média de 68% declarada pela plataforma; TikTok 96 e 5 — total 1.766 visualizações e 57 comentários genuínos. Um vídeo só é amostra pequena para julgar formato; a leitura registrada diz que a distribuição, neste vídeo, morou no YouTube Shorts, e a decisão é manter formato e cross-post medindo por plataforma, remedindo depois de 10 vídeos. Resultado: vídeo publicado nas três plataformas com pacote aprovado e registrado, comercial escalado, interação dentro dos tetos e nenhuma decisão de formato tomada com número que não sustenta decisão.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa e autossuficiente: posicionamento, engenharia reversa, produção, QA, pacote exato para as três plataformas, rota oficial, tetos de interação, medição em 24 horas e 7 dias.
- [`WORKFLOW.md`](WORKFLOW.md) — o ciclo de execução da referência à medição de 7 dias, etapa por etapa.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA, com placeholders e exemplo preenchido.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — tema, câmera, ritmo, contas e rotas das três plataformas, tetos e medição comentados, com as mesmas chaves da configuração da SKILL.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro do pacote de publicação e da medição, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada ciclo, item a item, com evidência.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir distribuição, retenção, produção e falhas por plataforma sem concluir com amostra pequena.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: amostra pequena, rota errada, suspensão, aprovação lenta.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com entrada, ação, resultado esperado, evidência e "reprova se".
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público da operação e como conferir antes de publicar.

## Como funciona por dentro

O mecanismo é **pacote exato aprovado uma vez, publicado por rota oficial nas três plataformas, medido por plataforma em janelas fixas**. Produção e publicação são separadas por um portão: vídeo, capa, legenda, primeiro comentário, contas e rotas são apresentados exatamente como vão ao ar, e a aprovação vale para aquele pacote nas plataformas listadas — não para "o vídeo de hoje" em abstrato, nem para plataforma fora da lista. A rota de cada plataforma é nomeada no pacote porque navegador automatizado com login salvo é o caminho conhecido para suspensão de conta, e no cross-post o risco é de três contas. Antes do portão, o QA confere o verificável; depois dele, a medição de 24 horas e 7 dias, separada por plataforma, alimenta o próximo roteiro, com amostra pequena declarada insuficiente em vez de virar veredito. Formato aprovado não é revertido sem experimento declarado: mudança de formato é teste com critério, não impulso.

## Limites principais

- **Não promete seguidores, alcance nem receita** em nenhuma das três plataformas. Constância, QA e rota oficial são controláveis; distribuição, não. Caso concreto: vídeo tecnicamente perfeito pode alcançar pouca gente nas três, e o registro declara isso sem culpar o roteiro com amostra de um dígito.
- **Publicar pela rota errada pode suspender a conta.** Navegador automatizado com login salvo está proibido no método onde isso já suspendeu conta; suspensão ou bloqueio para tudo e a retomada é só pela rota oficial.
- **Sem compra de seguidores, engajamento artificial ou mensagem em massa**, e interação genuína só dentro dos tetos combinados por dia e por plataforma, parando a qualquer aviso.
- **Comercial, reclamação e assunto sensível escalam para o dono.** A automação responde comentário comum; preço, cobrança e promessa são decisão de quem assina a conta.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Um ciclo está pronto quando: o pacote exato foi aprovado antes de publicar, cobrindo as três contas listadas; a publicação saiu pela rota oficial de cada plataforma, com rótulo de IA quando o conteúdo é gerado; os três links publicados foram relidos de volta; o primeiro comentário foi postado pelo dono; e a medição de 24 horas e de 7 dias está registrada por plataforma, com a leitura honesta da amostra. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com pacote, aprovação, links e medição por plataforma.

## Privacidade

Credencial de qualquer plataforma nunca entra em arquivo ou registro; login é pelo cofre ou pelo dono. Dado pessoal de comentarista não é coletado nem republicado, e métrica detalhada por plataforma é operação interna. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Atualização de 01/01/2027 — gancho visual e sonoro nos primeiros 3 segundos e veredito dos métodos de roteiro

Em linguagem simples: vídeo curto vive ou morre no começo. A regra que entrou no método é que os primeiros cerca de 3 segundos nunca são mortos: há um gancho visual e um gancho sonoro acontecendo juntos — algo se move, muda ou pulsa na tela ao mesmo tempo em que um som marca o acontecimento — sem o efeito abafar a voz. Cena vazia, tela parada esperando a fala começar ou efeito sonoro decorativo sem acontecimento visual reprovam no controle de qualidade, antes da aprovação do pacote.

**Como o gancho se escolhe.** O elemento varia pelo tema do vídeo — alerta, contagem, objeto que falha, antes e depois — mas a função é fixa: nos primeiros 3 segundos o espectador precisa ver e ouvir que algo está acontecendo e por que vale ficar. Gancho se escolhe por contexto e potencial, declarado no pacote, nunca aleatório; abertura nasce no nível máximo da escala de dinamicidade do método, e movimento fraco, lento, pequeno ou parcial reprova mesmo com roteiro bom. O controle de qualidade mede o começo quadro a quadro e confere voz contra efeito: efeito nunca cobre a fala, e legenda continua legível sobre o movimento.

**Veredito dos métodos de roteiro.** Três métodos de roteiro foram testados em operação e o veredito registrado é: entrega útil cedo, com especificidade, fica como regra permanente — o espectador recebe algo concreto nos primeiros segundos, não promessa vaga; "linha vende linha" fica como regra permanente — cada frase precisa vender a próxima, sem frase que só enche tempo; anti-molde como alavanca de retenção sai — variar por variar não segurou espectador, e dele sobrevive só o teste de troca de elemento como higiene dentro da regra de linha vende linha. A evidência é fraca e declarada: amostra pequena, um vídeo por método no teste original, sem causalidade provada; o veredito é regra de trabalho revisável por medição de retenção, não lei do formato. Artigo dedicado ao veredito só depois da consolidação das medições, para não publicar conclusão que o dado seguinte derruba.

Exemplo preenchido (fictício): vídeo fictício sobre uma bomba que perde pressão abre com o manômetro caindo e o som de alarme curto junto, legenda nomeando o problema, e a primeira frase já entrega o diagnóstico parcial que a segunda frase aprofunda. O mesmo roteiro abrindo com tela parada e "hoje vamos falar de bombas" reprova no gancho, mesmo com o conteúdo certo depois.
