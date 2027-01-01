# Metodologia de análise — Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder

## Para que serve, em linguagem simples

Medir se o método está funcionando sem inventar número: o que contar, com que denominador, em que período e que decisão cada número sustenta. Roteiro de teste é uma coisa ([`TESTES.md`](../TESTES.md)); resultado medido é outra, e os dois nunca se confundem.

Toda automação que faz algo no mundo — publica um post, envia uma candidatura, manda uma mensagem — tem um ponto cego: se o processo cai depois do efeito e antes de anotar que fez, ninguém sabe se aconteceu. Repetir pode duplicar; não repetir pode perder. O outbox (caixa de saída) fecha esse buraco com um registro antes do efeito: primeiro anota a intenção com uma chave única, depois executa, depois confirma. Se cair no meio, o registro diz onde a linha parou, e a recuperação pergunta ao mundo real — o post existe lá? — em vez de chutar.

## O que se mede

Medir por frente e período: intenções registradas (denominador), confirmadas, incertas abertas e idade delas, falhas com motivo, duplicações detectadas (meta zero) e recuperações que confirmaram sem repetir. Piloto em espelho de referência: 9 de 9 cenários de queda passaram em 23/12/2026, incluindo queda entre efeito e confirmação sem duplicar e o cenário de defeito achado por auditoria separada e corrigido no mesmo ciclo — número agregado e datado, sem dado de operação.

Toda contagem declara população, período e fonte. Conta que não fecha (partes somando diferente do total) é defeito do registro ou do critério, e se corrige na fonte — nunca ajustando o número derivado à mão.

## Como decidir o ajuste com esses números

- Denominador pequeno não sustenta taxa nem tendência: amostra mínima se declara como amostra insuficiente, sem conclusão de formato ou de método.
- Número piorando com o método aplicado é evidência contra o desenho atual, não contra quem mediu: ajusta-se o desenho ou encerra-se o teste no número combinado.
- Tempo economizado só com medição antes/depois no uso real; sem referência comparável, declara-se não estimado.
- Agregado que sai para material público é datado e sanitizado, sem empresa, pessoa ou desfecho individual.

## Exemplo preenchido (fictício)

Uma pessoa fictícia automatiza respostas a comentários da loja dela. Sem outbox, uma queda depois de responder e antes de anotar fez a rotina responder o mesmo cliente duas vezes com o mesmo texto. Com outbox: a intenção "responder comentário X com texto Y" ganha chave pelo conteúdo; a queda acontece no mesmo ponto; na recuperação, o verificador lê os comentários, encontra a resposta com a chave e confirma sem repetir. Resultado: 1 resposta, estado CONFIRMADO, e o registro mostra onde a linha tinha parado.

## Limites desta metodologia

- A recuperação depende de conseguir ler a superfície; onde não há leitura confiável, o estado honesto é INCERTO e a decisão é humana ou do agente com evidência.
- Chave pelo conteúdo trata repetição proposital idêntica como mesma intenção; repetir de propósito exige diferenciar o conteúdo.
- Outbox não torna efeito externo reversível nem seguro por si: aprovação do conteúdo exato continua sendo portão separado.
- Banco do outbox apagado apaga a proteção e a memória do período; arquivar ao desligar, nunca descartar em silêncio.
