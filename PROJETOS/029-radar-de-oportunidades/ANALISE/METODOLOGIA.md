# Metodologia de análise — Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar

## Para que serve, em linguagem simples

Medir se o método está funcionando sem inventar número: o que contar, com que denominador, em que período e que decisão cada número sustenta. Roteiro de teste é uma coisa ([`TESTES.md`](../TESTES.md)); resultado medido é outra, e os dois nunca se confundem.

É um radar para não perder oportunidade nem correr atrás de toda novidade: um script coleta em cadência combinada o que é quantificável (formato novo, ferramenta, repositório, mudança de plataforma) e só acorda o agente quando há novidade. Cada achado é pontuado com critério declarado e janela de tempo — aplicar agora, aplicar na rotina, observar ou projeto novo — e apresentado em lote pequeno com veredito e segurança já verificada. O que entra, entra primeiro dentro do que já existe; formato sem resultado depois do número combinado de testes morre com o medido registrado.

## O que se mede

Medir por período: achados coletados (denominador), apresentados em lote, aprovados para teste, testes com resultado medido, formatos encerrados sem resultado, descartes por segurança/licença/utilidade separados e alertas imediatos que eram de fato urgentes. Sem denominador, "o radar achou muita coisa boa" é impressão.

Toda contagem declara população, período e fonte. Conta que não fecha (partes somando diferente do total) é defeito do registro ou do critério, e se corrige na fonte — nunca ajustando o número derivado à mão.

## Como decidir o ajuste com esses números

- Denominador pequeno não sustenta taxa nem tendência: amostra mínima se declara como amostra insuficiente, sem conclusão de formato ou de método.
- Número piorando com o método aplicado é evidência contra o desenho atual, não contra quem mediu: ajusta-se o desenho ou encerra-se o teste no número combinado.
- Tempo economizado só com medição antes/depois no uso real; sem referência comparável, declara-se não estimado.
- Agregado que sai para material público é datado e sanitizado, sem empresa, pessoa ou desfecho individual.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que faz vídeo de culinária recebe do radar, num lote de três: um formato de abertura nova (janela curta, encaixa no canal), uma ferramenta de legenda (inferior à atual no teste, descartada com o medido registrado) e um repositório de automação (segurança verificada, licença incompatível com uso comercial — não adotado, apesar de limpo). Ela testa só o formato, em 3 vídeos combinados; retenção não melhora e o formato é encerrado com os números guardados. O radar rendeu uma decisão boa e duas recusas fundamentadas, sem dispersar o canal.

## Limites desta metodologia

- Radar coleta o quantificável e o publicado; oportunidade que não deixa rastro em fonte coletável não aparece, e cobertura parcial se declara.
- Pontuação ordena atenção, não prevê resultado: nota alta com janela errada continua sendo espera.
- Apresentar em lotes protege o foco, mas atrasa achado de janela curtíssima — por isso o limiar de alerta imediato existe e é combinado antes.
- Validação curta prova comportamento no período, não tendência de longo prazo; método publicado declara o período e o denominador.
