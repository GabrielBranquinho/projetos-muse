# Prompt pronto — Currículo ATS Perfeito

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo um currículo que o sistema de triagem automática das empresas (o ATS, que recebe candidaturas e busca candidatos por palavra-chave) consiga ler sem erro e que continue verdadeiro para o recrutador que lê depois. Em linguagem simples: antes de um recrutador ver o seu currículo, um robô lê primeiro, e currículo em duas colunas, tabela ou imagem pode sumir dessa leitura. O prompt já carrega as regras que não podem ficar de fora: coluna única, palavra-chave só quando corresponde a atividade real, lacuna declarada em vez de preenchida com chute e nenhuma experiência, certificado ou nível inventado. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, junto do seu currículo base, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de enviar o currículo a qualquer vaga: é a evidência de que o método foi seguido, não só o arquivo bonito.
4. **Guarde o pacote inteiro** (currículo, diagnóstico, matriz, lacunas e perguntas) onde a configuração definir, para a próxima versão partir da matriz e não de um PDF antigo.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<CURRICULO_BASE>` | O arquivo ou texto do currículo que você já tem. | currículo fictício em PDF de uma auxiliar de cozinha |
| `<FUNCAO_DESEJADA>` | A função que esta versão do currículo persegue, uma só. | auxiliar de cozinha |
| `<ANUNCIO_DA_VAGA>` | O texto completo do anúncio, quando houver vaga real; sem vaga, escreva "nenhum". | nenhum, versão geral para banco de talentos |
| `<FATOS_E_LIMITES>` | O que você fez de verdade e o que não tem: formação, cursos, vivência e ausências. | curso de manipulação de alimentos concluído; sem experiência formal em restaurante |
| `<QUEM_APROVA>` | Quem aprova o currículo final e qualquer envio em seu nome. | eu aprovo o arquivo exato antes de qualquer candidatura |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Currículo ATS Perfeito" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Currículo base: <CURRICULO_BASE>
- Função desejada: <FUNCAO_DESEJADA>
- Anúncio da vaga: <ANUNCIO_DA_VAGA>
- Fatos e limites: <FATOS_E_LIMITES>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Audite o arquivo original como a máquina lê (extração de
  texto, fontes, imagens, metadados e ordem de leitura) e
  diagnostique o conteúdo antes de reescrever qualquer linha.
- Monte a matriz competência × evidência × versão antes de
  escrever: competência sem evidência não entra, vira lacuna
  declarada e pergunta exata.
- Coluna única, texto de verdade, seções com nomes padrão,
  datas num formato só, sem tabela, imagem, ícone, caixa de
  texto, cabeçalho, rodapé ou foto.
- Verbo conservador: quem observou não vira quem executou,
  curso não vira diploma e nível de idioma não sobe.
- Palavra-chave do anúncio só entra quando corresponde a
  atividade real documentada, na terminologia do anúncio e
  natural na frase; requisito sem atividade é lacuna.
- Entregue o pacote inteiro: currículo em PDF de texto
  selecionável, diagnóstico, matriz, análise de lacunas e
  perguntas exatas. Sem promessa de entrevista nem nota de
  aderência inventada.
- Se eu usar candidatura automática de vagas, esta skill roda
  no onboarding: pede o currículo base, gera as versões por
  função e a triagem candidata usando esse currículo ATS.
- Enviar o currículo, candidatar ou alterar perfil em portal
  exige minha aprovação sobre o arquivo e o destino exatos.
  Se faltar dado essencial, pergunte antes de escrever.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Currículo ATS Perfeito" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Currículo base: currículo fictício em PDF de uma auxiliar
  de cozinha
- Função desejada: auxiliar de cozinha
- Anúncio da vaga: nenhum, versão geral para banco de
  talentos
- Fatos e limites: curso de manipulação de alimentos
  concluído; sem experiência formal em restaurante
- Quem aprova: eu aprovo o arquivo exato antes de qualquer
  candidatura

Regras da execução:
- Audite o arquivo original como a máquina lê (extração de
  texto, fontes, imagens, metadados e ordem de leitura) e
  diagnostique o conteúdo antes de reescrever qualquer linha.
- Monte a matriz competência × evidência × versão antes de
  escrever: competência sem evidência não entra, vira lacuna
  declarada e pergunta exata.
- Coluna única, texto de verdade, seções com nomes padrão,
  datas num formato só, sem tabela, imagem, ícone, caixa de
  texto, cabeçalho, rodapé ou foto.
- Verbo conservador: quem observou não vira quem executou,
  curso não vira diploma e nível de idioma não sobe.
- Palavra-chave do anúncio só entra quando corresponde a
  atividade real documentada, na terminologia do anúncio e
  natural na frase; requisito sem atividade é lacuna.
- Entregue o pacote inteiro: currículo em PDF de texto
  selecionável, diagnóstico, matriz, análise de lacunas e
  perguntas exatas. Sem promessa de entrevista nem nota de
  aderência inventada.
- Se eu usar candidatura automática de vagas, esta skill roda
  no onboarding: pede o currículo base, gera as versões por
  função e a triagem candidata usando esse currículo ATS.
- Enviar o currículo, candidatar ou alterar perfil em portal
  exige minha aprovação sobre o arquivo e o destino exatos.
  Se faltar dado essencial, pergunte antes de escrever.
```

Resultado esperado desse pedido, em linguagem simples: o pacote volta com o diagnóstico do PDF fictício, a matriz ligando cada competência à prova dela, o currículo em coluna única pronto para banco de talentos, a lacuna de experiência formal declarada sem maquiagem e as perguntas cuja resposta mudaria o texto — para a sua aprovação antes de qualquer envio, sem promessa de chamada.

## Como conferir a resposta do agente

- O diagnóstico cita fato e consequência da auditoria técnica e do conteúdo, inclusive o que já estava certo.
- Cada competência do currículo aponta para uma linha da matriz com evidência e qualificador; vivência está separada de execução.
- A extração simples do PDF final lê nome, título, contato e seções na ordem, sem frase colada nem seção sumida.
- Nenhuma palavra-chave aparece sem atividade real por trás, e requisito ausente está na análise de lacunas, não disfarçado no texto.
- As perguntas exatas nomeiam o fato que falta e por que ele importa; marcador entre colchetes não foi para o PDF de envio.
- Auditoria de fidelidade feita por quem não escreveu, ou pacote declarado não auditado e pendente.

## Limites deste prompt

- **Não garante entrevista.** Cada empresa usa um sistema, e boa parte da triagem continua humana ou por formulário; o que está sob controle é legibilidade e verdade.
- **Não inventa aderência.** Sem anúncio lido por inteiro, não há classificação de requisito; com anúncio, classifica-se requisito a requisito, sem percentual inventado.
- **Não substitui documento.** Registro, certificado e habilitação só entram com comprovação; o prompt não cria papel que a pessoa não tem.

## Erros comuns ao usar este prompt

- Pedir "currículo que passa em todo ATS": certeza que ninguém tem; peça legibilidade conferida por extração e fidelidade frase a frase.
- Colar só o anúncio sem o currículo base: sem fonte de fato, o agente só pode inventar, e inventar é proibido pelo método.
- Aprovar o PDF pela tela sem ler a extração: tela é leitura humana; quem tria primeiro é a máquina.
- Enviar a versão completa para vaga específica: um objetivo por versão; a completa é para banco de talentos geral.

## Critério de pronto e evidência

O pacote está pronto quando auditoria técnica, diagnóstico, matriz, documento na arquitetura da skill, conferência de extração e visual, lacunas classificadas e perguntas exatas existem juntos, e a auditoria independente de fidelidade foi feita por quem não escreveu — ou o pacote está declarado não auditado e pendente, nunca pronto auditado. A evidência é o pacote conferível item a item pelo checklist de entrega da [`SKILL.md`](SKILL.md), não a aparência do PDF.

## Privacidade

Currículo de verdade leva nome, cidade e estado, telefone e e-mail; esta skill e este prompt, que são genéricos e adaptáveis por placeholders, não levam dado pessoal de ninguém. Documento, endereço completo, data de nascimento e credencial nunca entram em arquivo publicado nem em registro compartilhável; dado que a empresa pede depois vai no formulário dela, digitado pela própria pessoa quando for sensível.
