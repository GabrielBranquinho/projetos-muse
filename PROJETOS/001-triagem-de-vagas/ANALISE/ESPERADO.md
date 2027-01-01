# Esperado — base de medição vigente da triagem de vagas (01/01/2027)

Em linguagem simples: este arquivo declara qual é a população e o método por trás dos números agregados públicos do projeto 001, para ninguém somar número de método antigo com número de método novo fingindo que é a mesma conta. Dashboard derivado nunca se corrige à mão: se o número parecer errado, o defeito está no registro ou no critério, e corrige-se a fonte.

## População e método vigentes

- **Método:** rodada sequencial completa nos sete portais configurados, um por vez com registro fechado e relido, depois nas páginas oficiais de carreira configuradas; leitura completa de cada anúncio; critério binário decidindo (função alinhada, requisitos obrigatórios reais, piso salarial quando informado, local e escala aceitáveis, desqualificadores ausentes); nota só como prioridade entre as que passaram; deduplicação entre fontes antes de somar; fonte bloqueada registrada como bloqueada, sem fingir envio.
- **Unidade de contagem do registro:** linha de registro operacional. Linha não é candidatura enviada: inclui vaga avaliada, reprovada com motivo, a verificar, bloqueada e repetição reconhecida na deduplicação. Quem lê agregado como "candidaturas" lê errado, e é para isso que este arquivo existe.
- **O que sai público:** só agregado datado e sanitizado, com denominador. Empresa, vaga, salário e desfecho individual nunca entram.

## Agregados conferidos em 01/01/2027

| Fonte do registro | Contagem | Data da conferência |
|---|---:|---|
| Planilha de registro operacional, aba de vagas (linhas de dados, sem cabeçalho) | 1.319 | 01/01/2027 |
| Planilha de registro operacional, aba de execuções (linhas de dados, sem cabeçalho) | 140 | 01/01/2027 |
| Registro operacional em arquivo (linhas totais) | 3.778 | 01/01/2027 |

As três contagens medem coisas diferentes e não se somam: a planilha é o registro estruturado, o arquivo é o registro operacional completo da frente, e execução é rodada, não vaga. A última execução registrada na planilha até a conferência era de 01/01/2027.

## Baseline anterior, rotulado e não somável

O baseline público anterior (04/12/2026 a 12/12/2026: 33 checagens, 194 vagas avaliadas, 2 com nota 80 ou mais, 21 entre 70–79, 171 descartadas abaixo de 70, 4 candidaturas enviadas e 2 respostas registradas até 12/12/2026) continua válido como registro datado daquele período e daquele método, em que a nota classificava. Ele não se soma com a base nova, porque população, cobertura e critério mudaram. Comparar os dois sem declarar a troca é o erro que esta regeneração corrige.

## Como conferir

1. Os scripts em [`../scripts/README.md`](../scripts/README.md) conferem qualquer registro no formato da tabela: soma de componentes, ids, deduplicação e painel recalculado sem escrever nada.
2. Agregado público novo só entra com data, denominador e método declarados aqui, no mesmo ciclo em que o dashboard muda.
3. Conta que não fecha é defeito do registro ou do critério; corrige-se na fonte e regenera-se o derivado.

## Exemplo preenchido (fictício)

Uma pessoa fictícia lê "1.319 linhas de vagas" e pergunta quantas candidaturas foram enviadas. A resposta honesta, por este arquivo: o agregado público não diz isso, porque linha de registro não é candidatura; quem opera sabe pelo registro privado dela, e o público recebe só o agregado datado com o denominador certo.
