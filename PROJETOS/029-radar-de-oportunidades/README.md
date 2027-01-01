# 029 — Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar

É um radar para não perder oportunidade nem correr atrás de toda novidade: um script coleta em cadência combinada o que é quantificável (formato novo, ferramenta, repositório, mudança de plataforma) e só acorda o agente quando há novidade. Cada achado é pontuado com critério declarado e janela de tempo — aplicar agora, aplicar na rotina, observar ou projeto novo — e apresentado em lote pequeno com veredito e segurança já verificada. O que entra, entra primeiro dentro do que já existe; formato sem resultado depois do número combinado de testes morre com o medido registrado. Dificuldade de adoção: **média** — o método exige disciplina de registro e portão, e reprovação ou espera fazem parte normal do processo, não são falha pessoal.

- Categoria: Automação agêntica (Automações)
- Estado: método documentado e reproduzível nesta pasta, publicado em 01/01/2027; a evidência de cada execução fica no registro de quem usa

## Como usar

1. Baixe o [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente de IA (Muse, Claude Code ou outra). Ele é autossuficiente: mecanismo, entrevista de adaptação, exemplo preenchido, portões e limites.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) trocando cada placeholder `<...>` pelos seus dados e critérios.
3. Responda à entrevista de adaptação antes da primeira execução; campo sem resposta vira pergunta, nunca invenção.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores; os comentários dizem o que cada chave recebe e o que acontece se errar.
5. Na primeira execução, confira o registro gerado contra a fonte real (leitura de volta) antes de deixar o método rodar sozinho nos ciclos seguintes.

Sem conectores, o método continua de pé com o que você fornecer (links, exportações, listas), declarando o que ficou sem verificar. Sem agendamento, cada execução é disparada por você.

## Exemplo de uso completo (fictício)

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal.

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


## Como funciona por dentro (técnico)

- **coleta mecânica, agente só com novidade:** script coleta em cadência combinada nos domínios definidos pelo dono e só acorda o agente com novidade, para não gastar modelo em varredura vazia; falha de coleta é novidade, nunca silêncio fingido de "nada novo".
- **pontuação com critério e janela:** cada oportunidade recebe nota por critério declarado (impacto, esforço, janela, encaixe no que já existe) e rótulo de urgência; probabilidade nunca se apresenta como certeza, e alerta imediato só acima do limiar combinado e dentro da janela curta — o resto junta em relatório periódico.
- **lotes pequenos com veredito:** achados se apresentam de três em três, cada um com título, o que faz em linguagem fácil, veredito com recomendação e segurança verificada em explicação simples (pode confiar, nível de alerta leve/médio/grave); lote aprovado testa, o resto espera sem cobrar de novo.
- **testar dentro do que já existe:** implementar primeiro o que cabe no nicho, na marca e no planejamento atuais, como camada de qualidade dentro do estilo provado; ferramenta nova inferior à atual se descarta mesmo economizando custo, e serviço cuja gratuidade depende de lembrar de cancelar antes da cobrança não se conecta.
- **segurança antes de executar terceiro:** código de terceiro não executa direto: alerta de segurança é sinal, não prova nem descarte automático; lê-se o código sem executar, confere-se reputação da fonte e licença, e o veredito separa segurança, licença e utilidade — limpo não significa adotado, gratuito para baixar não significa livre para monetizar.
- **validação antes de virar método:** rodar o radar por período de validação combinado antes de publicar o método, compilando o que deu e o que não deu resultado com prova comparativa; formato ou teste sem resultado depois do número combinado de testes é encerrado com o medido registrado, não defendido por apego.

## Limites principais

- Radar coleta o quantificável e o publicado; oportunidade que não deixa rastro em fonte coletável não aparece, e cobertura parcial se declara.
- Pontuação ordena atenção, não prevê resultado: nota alta com janela errada continua sendo espera.
- Apresentar em lotes protege o foco, mas atrasa achado de janela curtíssima — por isso o limiar de alerta imediato existe e é combinado antes.
- Validação curta prova comportamento no período, não tendência de longo prazo; método publicado declara o período e o denominador.

## Critério de pronto e evidência

Uma execução está pronta quando o critério registrado antes foi conferido na fonte, os portões foram respeitados, o registro foi atualizado no mesmo ciclo e o não verificado está nomeado. Medir por período: achados coletados (denominador), apresentados em lote, aprovados para teste, testes com resultado medido, formatos encerrados sem resultado, descartes por segurança/licença/utilidade separados e alertas imediatos que eram de fato urgentes. Sem denominador, "o radar achou muita coisa boa" é impressão.

## Privacidade

Sua ficha real e seus registros ficam fora de qualquer repositório público. Nunca entram em registro compartilhável: documento, telefone, endereço completo, credencial ou dado de contato de terceiro. Senha só pelo cofre do ambiente ou digitada por você. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 008 inventaria skills e ferramentas já adotadas; este 029 varre o que ainda não entrou e decide com validação. O 020 põe o script coletando na frente; o 029 usa esse padrão para oportunidade. O 016 curadoria cursos; o radar é a mesma disciplina de curadoria aplicada a formato e ferramenta.

## Erros comuns

- **Correr atrás de toda novidade:** radar sem limiar vira dispersão com nome bonito; correção: pontuação com critério, janela declarada e lote pequeno com veredito.
- **Adotar pelo anúncio:** ferramenta promete, teste no uso real decide; correção: lote aprovado testa dentro do projeto existente e o medido fica registrado.
- **Confundir limpo com adotado:** segurança, licença e utilidade são julgamentos separados; correção: veredito nomeia os três, e gratuito para baixar não é livre para monetizar.
- **Formato sem resultado defendido por apego:** teste que nunca morre consome a cadência; correção: número combinado de testes e encerramento com o medido guardado.
- **Alerta imediato para tudo:** urgência inflada treina o dono a ignorar o radar; correção: limiar combinado, resto em relatório periódico.

## Perguntas frequentes

**Radar não é só acompanhar notícia de tecnologia?** Notícia informa; radar coleta com critério, pontua janela, apresenta com veredito e testa com medido. Sem decisão e teste, é leitura, não radar.

**Com que frequência coletar?** Na cadência em que a janela das oportunidades se move no seu domínio, combinada na entrevista; coletar mais rápido que a capacidade de testar só acumula fila.

**E oportunidade fora dos domínios definidos?** Entra como proposta de ampliar domínio, com decisão do dono, não como coleta silenciosa nova — domínio que cresce sozinho dispersa o foco que o radar existe para proteger.

## Alternativas descartadas

Alternativas descartadas: acompanhar tudo manualmente (custo de atenção alto e cobertura irregular); adotar ferramenta nova a cada lançamento (identidade e processo mudando toda semana); radar só de formato ou só de ferramenta (oportunidade mora nos dois e um muda o outro); publicar o método antes de validar (promessa sem prova comparativa). A escolha é coleta mecânica com julgamento em lote e validação com denominador, porque oportunidade boa perdida e novidade ruim adotada são os dois erros que o desenho precisa evitar ao mesmo tempo.
