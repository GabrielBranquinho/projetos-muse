---
name: radar-de-oportunidades
description: Coleta oportunidades por script em cadência combinada, pontua com critério declarado e janela de tempo, apresenta em lotes pequenos com veredito e segurança verificada, testa dentro do que já existe e mata formato sem resultado.
---

# Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar — SKILL

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação antes de começar e nunca presumir os dados do autor original.

## O que é, em linguagem simples

É um radar para não perder oportunidade nem correr atrás de toda novidade: um script coleta em cadência combinada o que é quantificável (formato novo, ferramenta, repositório, mudança de plataforma) e só acorda o agente quando há novidade. Cada achado é pontuado com critério declarado e janela de tempo — aplicar agora, aplicar na rotina, observar ou projeto novo — e apresentado em lote pequeno com veredito e segurança já verificada. O que entra, entra primeiro dentro do que já existe; formato sem resultado depois do número combinado de testes morre com o medido registrado.

## Quando usar e quando não usar

Use quando o problema descrito acima é real no seu trabalho e você quer o método com portões, registro e limite declarado. Não use como promessa de resultado, não use para pular aprovação de gasto, publicação ou ação em nome de outra pessoa, e não use com dado factual faltante completado pelo valor plausível: campo sem resposta vira pergunta exata ao dono.

## Entrevista de adaptação (antes de começar)

1. Quais domínios o radar cobre (formato, ferramenta, economia, tecnologia) e quais ficam fora?
2. Qual a cadência de coleta e o limiar para alerta imediato versus relatório periódico?
3. Quais critérios pontuam uma oportunidade e com que pesos?
4. Quantos testes um formato ganha antes de ser encerrado sem resultado?
5. O que nunca entra (pago sem decisão, serviço que vira cobrança por esquecimento, fora do nicho)?

Registre as respostas em uma ficha de configuração e confirme com o dono antes da primeira execução. Placeholder sem resposta conhecida fica vazio e vira pergunta quando necessário, nunca invenção.

## O mecanismo, peça por peça

- **coleta mecânica, agente só com novidade:** script coleta em cadência combinada nos domínios definidos pelo dono e só acorda o agente com novidade, para não gastar modelo em varredura vazia; falha de coleta é novidade, nunca silêncio fingido de "nada novo".
- **pontuação com critério e janela:** cada oportunidade recebe nota por critério declarado (impacto, esforço, janela, encaixe no que já existe) e rótulo de urgência; probabilidade nunca se apresenta como certeza, e alerta imediato só acima do limiar combinado e dentro da janela curta — o resto junta em relatório periódico.
- **lotes pequenos com veredito:** achados se apresentam de três em três, cada um com título, o que faz em linguagem fácil, veredito com recomendação e segurança verificada em explicação simples (pode confiar, nível de alerta leve/médio/grave); lote aprovado testa, o resto espera sem cobrar de novo.
- **testar dentro do que já existe:** implementar primeiro o que cabe no nicho, na marca e no planejamento atuais, como camada de qualidade dentro do estilo provado; ferramenta nova inferior à atual se descarta mesmo economizando custo, e serviço cuja gratuidade depende de lembrar de cancelar antes da cobrança não se conecta.
- **segurança antes de executar terceiro:** código de terceiro não executa direto: alerta de segurança é sinal, não prova nem descarte automático; lê-se o código sem executar, confere-se reputação da fonte e licença, e o veredito separa segurança, licença e utilidade — limpo não significa adotado, gratuito para baixar não significa livre para monetizar.
- **validação antes de virar método:** rodar o radar por período de validação combinado antes de publicar o método, compilando o que deu e o que não deu resultado com prova comparativa; formato ou teste sem resultado depois do número combinado de testes é encerrado com o medido registrado, não defendido por apego.

## Como usar, passo a passo

1. Definir domínios, fontes e cadência; script coleta e compara com o já visto, acordando o agente só com novidade ou falha.
2. Pontuar cada achado com o critério declarado e rotular a janela: agora, rotina, observar ou projeto novo.
3. Apresentar em lotes de três com veredito, recomendação e segurança verificada; dono aprova o lote que testa.
4. Testar o aprovado dentro do projeto existente, mostrando o resultado no uso real, não pelo anúncio da ferramenta.
5. Registrar o medido de cada teste; encerrar formato sem resultado no número combinado de testes.
6. Ao fim do período de validação, compilar comparativo do que deu e não deu resultado antes de declarar o método pronto.

## Portões de aprovação

- Nenhum código de terceiro executa sem verificação de segurança e licença; inconclusivo declara o que não deu para ver.
- Gastar, assinar ou ceder direitos é sempre decisão do dono, nunca do radar.
- Complemento aprovado para método existente espera o ciclo corrente daquele método terminar; avisa-se uma vez, sem aplicar por conta própria.
- Número e afirmação vindos de discussão ou anúncio só entram depois de conferidos na fonte original; sem conferência, rotula-se relato não conferido ou não entra.

Gastar qualquer valor, decisão comercial ou sensível, publicar em nome do dono e apagar dados são sempre decisão do dono, com o conteúdo exato na frente. "PARAR TUDO" suspende execuções e agendamentos.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal. Todos os nomes e valores do exemplo são inventados para mostrar o método funcionando; não são dados de ninguém, e biografia real disfarçada de exemplo reprova.

## Configuração de exemplo (placeholders)

Ver [`CONFIG.example.yaml`](CONFIG.example.yaml) ao lado desta skill: cada chave comentada diz o que recebe e o que acontece se errar. Configuração real, com dado seu, fica fora de repositório público.

## Template embutido

O registro de cada execução usa [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com exemplo preenchido fictício. Registro é evidência: sem ele, o que aconteceu é memória, e memória não audita.

## Critério de pronto e evidência

Pronto é: critério registrado antes, execução com leitura de volta na fonte, portões respeitados, registro atualizado no mesmo ciclo e limites declarados com o não verificado nomeado. A conferência item a item está em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e o roteiro executável em [`TESTES.md`](TESTES.md). Medir por período: achados coletados (denominador), apresentados em lote, aprovados para teste, testes com resultado medido, formatos encerrados sem resultado, descartes por segurança/licença/utilidade separados e alertas imediatos que eram de fato urgentes. Sem denominador, "o radar achou muita coisa boa" é impressão.

## Limites honestos

- Radar coleta o quantificável e o publicado; oportunidade que não deixa rastro em fonte coletável não aparece, e cobertura parcial se declara.
- Pontuação ordena atenção, não prevê resultado: nota alta com janela errada continua sendo espera.
- Apresentar em lotes protege o foco, mas atrasa achado de janela curtíssima — por isso o limiar de alerta imediato existe e é combinado antes.
- Validação curta prova comportamento no período, não tendência de longo prazo; método publicado declara o período e o denominador.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md).

## Privacidade

Dado pessoal, credencial, documento e registro real de operação ficam fora de arquivo público: exemplo é fictício e declarado, configuração é placeholder, documento só aparece mascarado com X. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

Relação com os projetos vizinhos: o 008 inventaria skills e ferramentas já adotadas; este 029 varre o que ainda não entrou e decide com validação. O 020 põe o script coletando na frente; o 029 usa esse padrão para oportunidade. O 016 curadoria cursos; o radar é a mesma disciplina de curadoria aplicada a formato e ferramenta.

## Erros comuns e bloqueios

- **Correr atrás de toda novidade:** radar sem limiar vira dispersão com nome bonito; correção: pontuação com critério, janela declarada e lote pequeno com veredito.
- **Adotar pelo anúncio:** ferramenta promete, teste no uso real decide; correção: lote aprovado testa dentro do projeto existente e o medido fica registrado.
- **Confundir limpo com adotado:** segurança, licença e utilidade são julgamentos separados; correção: veredito nomeia os três, e gratuito para baixar não é livre para monetizar.
- **Formato sem resultado defendido por apego:** teste que nunca morre consome a cadência; correção: número combinado de testes e encerramento com o medido guardado.
- **Alerta imediato para tudo:** urgência inflada treina o dono a ignorar o radar; correção: limiar combinado, resto em relatório periódico.

Bloqueio de fonte, conta ou plataforma para só aquela parte da execução, com o fato registrado e a conduta declarada; tentativa repetida em loop contra bloqueio é defeito, não persistência.

## Perguntas frequentes

**Radar não é só acompanhar notícia de tecnologia?** Notícia informa; radar coleta com critério, pontua janela, apresenta com veredito e testa com medido. Sem decisão e teste, é leitura, não radar.

**Com que frequência coletar?** Na cadência em que a janela das oportunidades se move no seu domínio, combinada na entrevista; coletar mais rápido que a capacidade de testar só acumula fila.

**E oportunidade fora dos domínios definidos?** Entra como proposta de ampliar domínio, com decisão do dono, não como coleta silenciosa nova — domínio que cresce sozinho dispersa o foco que o radar existe para proteger.

## Alternativas descartadas e por quê

Alternativas descartadas: acompanhar tudo manualmente (custo de atenção alto e cobertura irregular); adotar ferramenta nova a cada lançamento (identidade e processo mudando toda semana); radar só de formato ou só de ferramenta (oportunidade mora nos dois e um muda o outro); publicar o método antes de validar (promessa sem prova comparativa). A escolha é coleta mecânica com julgamento em lote e validação com denominador, porque oportunidade boa perdida e novidade ruim adotada são os dois erros que o desenho precisa evitar ao mesmo tempo.
