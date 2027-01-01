# Workflow — Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar

## Para que serve este arquivo, em linguagem simples

Este arquivo mostra a ordem em que as coisas acontecem, do pedido até o registro fechado, para você conferir o fluxo inteiro antes da primeira execução e saber onde cada portão para o processo. A regra completa está no [`SKILL.md`](SKILL.md); aqui é o mapa do caminho.

É um radar para não perder oportunidade nem correr atrás de toda novidade: um script coleta em cadência combinada o que é quantificável (formato novo, ferramenta, repositório, mudança de plataforma) e só acorda o agente quando há novidade. Cada achado é pontuado com critério declarado e janela de tempo — aplicar agora, aplicar na rotina, observar ou projeto novo — e apresentado em lote pequeno com veredito e segurança já verificada. O que entra, entra primeiro dentro do que já existe; formato sem resultado depois do número combinado de testes morre com o medido registrado.

## Antes de começar: o que precisa existir

- Entrevista de adaptação respondida e confirmada (perguntas no [`SKILL.md`](SKILL.md)).
- Configuração sua a partir do [`CONFIG.example.yaml`](CONFIG.example.yaml), fora de repositório público.
- Critério de pronto registrado antes de executar, com denominador quando houver contagem.
- Canal de aviso e de veredito combinados; exceção permanente nomeada (gasto, comercial, sensível, apagar: decisão do dono).

## Fluxo passo a passo

1. Definir domínios, fontes e cadência; script coleta e compara com o já visto, acordando o agente só com novidade ou falha.
2. Pontuar cada achado com o critério declarado e rotular a janela: agora, rotina, observar ou projeto novo.
3. Apresentar em lotes de três com veredito, recomendação e segurança verificada; dono aprova o lote que testa.
4. Testar o aprovado dentro do projeto existente, mostrando o resultado no uso real, não pelo anúncio da ferramenta.
5. Registrar o medido de cada teste; encerrar formato sem resultado no número combinado de testes.
6. Ao fim do período de validação, compilar comparativo do que deu e não deu resultado antes de declarar o método pronto.

Cada etapa registra o que fez antes de passar para a seguinte: estado externo atualizado no mesmo ciclo é o que permite retomar depois de queda, troca de agente ou pausa longa sem reconstruir da memória.

## Portões de aprovação (resumo)

- Nenhum código de terceiro executa sem verificação de segurança e licença; inconclusivo declara o que não deu para ver.
- Gastar, assinar ou ceder direitos é sempre decisão do dono, nunca do radar.
- Complemento aprovado para método existente espera o ciclo corrente daquele método terminar; avisa-se uma vez, sem aplicar por conta própria.
- Número e afirmação vindos de discussão ou anúncio só entram depois de conferidos na fonte original; sem conferência, rotula-se relato não conferido ou não entra.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal.

## Limites, com caso concreto

- Radar coleta o quantificável e o publicado; oportunidade que não deixa rastro em fonte coletável não aparece, e cobertura parcial se declara.
- Pontuação ordena atenção, não prevê resultado: nota alta com janela errada continua sendo espera.
- Apresentar em lotes protege o foco, mas atrasa achado de janela curtíssima — por isso o limiar de alerta imediato existe e é combinado antes.
- Validação curta prova comportamento no período, não tendência de longo prazo; método publicado declara o período e o denominador.

## Critério de pronto e evidência

Fluxo fechado é: etapas executadas na ordem, portões respeitados, leitura de volta na fonte, registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) atualizado e não verificado nomeado. Medir por período: achados coletados (denominador), apresentados em lote, aprovados para teste, testes com resultado medido, formatos encerrados sem resultado, descartes por segurança/licença/utilidade separados e alertas imediatos que eram de fato urgentes. Sem denominador, "o radar achou muita coisa boa" é impressão.

## Privacidade

Registro real, dado pessoal e credencial ficam fora de arquivo público; exemplo é fictício e declarado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).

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
