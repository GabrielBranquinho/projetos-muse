# Projetos Muse

Biblioteca pública de 28 projetos ativos (mais 1 pasta-ponte) reais de automação com agentes de IA, cada um em pasta própria com uma `SKILL.md` autossuficiente: baixe o arquivo, coloque na sua IA (Muse, Claude Code ou outra) e reproduza o projeto adaptado à sua realidade, sem buracos.

Repositório renomeado de `automacoes-muse` para `projetos-muse` em 15/12/2026; a URL antiga redireciona. Licença MIT.

## Comece por aqui

Três exemplos concretos do que há aqui dentro:

1. **[Triagem agêntica de vagas](PROJETOS/001-triagem-de-vagas/README.md)** — começa pelo currículo da pessoa, com a [skill completa integrada](PROJETOS/001-triagem-de-vagas/SKILL-INTEGRADA-ATS.md) juntando currículo ATS e candidatura automática num documento único, e lê cada anúncio por completo nas fontes configuradas (portais e, quando houver, empresa/comunidade de talentos cadastrada, com alertas por e-mail e site externo de carreiras) e decide candidatar ou não por portões binários (função alinhada, requisitos reais, piso salarial, local, desqualificadores), sem nota inventada e sem envio fingido quando há bloqueio.
2. **[Monitoramento de imóveis para alugar e comprar](PROJETOS/002-monitoramento-de-imoveis/README.md)** — acompanha aluguéis e vendas com teto rígido de custo total mensal, filtros de preço e proximidade conferidos, e relatório semanal só do que mudou.
3. **[Concursos públicos e plano de estudos para a prova](PROJETOS/003-concursos-e-superplano/README.md)** — monitora concursos de nível médio, cruza edital com o perfil real e monta plano de estudos por subtema, com exercícios, gabarito e análise de como a banca cobra.

## Duas categorias: Automações × Ferramentas de produtividade e análise

**Automações** são os projetos de fato, que operam algo no mundo real com as skills dentro deles: 001 triagem de vagas, 002 monitoramento de imóveis, 003 concursos e plano de estudos, 004 central de monitoramento, 005 indústria automática, 009 salvos do Instagram, 010 currículos e perfis, 013 retenção de conhecimento, 015 organização de conversas, 016 academia de desenvolvimento, 018 checklist por projeto, 019 vigia de estado e 029 radar de oportunidades com validação.

**Ferramentas de produtividade e análise** são método e skill reutilizável que sustenta as automações: 007 sistema operacional do agente, 008 biblioteca de skills, 011 eficiência de token, 012 agente de especificação, 014 engenharia reversa de vídeo e QA, 017 ferramentas complementares, 020 script na frente, 021 sobrecarga de coordenação, 022 protocolo de verificação, 023 superfície nova e auditoria, 024 auditoria padrão perfeito, 025 estilo do dono, 026 auditor antes do pronto, 027 contexto em pastas e 028 outbox antes do efeito externo. A pasta 006 é ponte para o 008. As pastas não se movem por categoria: os links já divulgados continuam valendo, e a categoria vive nesta camada de leitura.

## Como usar em 3 passos

1. Escolha um projeto na tabela abaixo e baixe o `SKILL.md` dele.
2. Anexe o arquivo ao seu agente de IA — Muse, Claude Code ou outro; a skill é autossuficiente e não depende de um fornecedor específico.
3. Cole a mensagem do `PROMPT.md` ao lado da skill, trocando cada placeholder `<...>` pelos seus dados e critérios. Placeholder sem resposta conhecida vira pergunta ao dono, nunca invenção.

Quem quiser tudo de uma vez pode baixar a [SKILL-COMPLETA](SKILL-COMPLETA/SKILL.md), um único arquivo com 32 entradas integrais (os 28 projetos ativos + as 4 skills integrais da biblioteca) e apêndice das 13 pontes.


https://github.com/user-attachments/assets/54fdd1ad-8794-48fb-b255-63b413fd9685


## Apoie este repositório / Support this repository — código de convite do Muse: `59FREV`

Este repositório é mantido com o Muse, o agente pessoal de IA da Meta: cada projeto aqui foi construído, testado e documentado com ele, e os tokens são o combustível para continuar — novas automações, manutenção dos projetos e meu estudo. Se você for entrar no Muse, resgate meu código de convite nas Configurações **em até 48 horas após criar a conta**: você e eu ganhamos **1 bilhão de tokens** cada, nos termos da tela de convite, sem custo para você. É uma forma de apoiar este trabalho e ainda começar com saldo de sobra para construir o seu. Entre em https://muse.ai/join; no aplicativo, Configurações > Resgatar código de indicação; na web, Configurações > Geral > Uso > Resgatar código de convite. Código gratuito: nunca pague por um código de convite.

*This repository is maintained with Muse, Meta's personal AI agent: every project here was built, tested and documented with it, and tokens are the fuel to keep going — new automations, project maintenance and my studies. If you join Muse, redeem my invite code in Settings **within 48 hours of creating your account**: we both get **1 billion tokens**, under the terms on the invite screen, at no cost to you. It is a way to support this work and still start with plenty of balance to build your own. Join at https://muse.ai/join; in the app, Settings > Redeem referral code; on the web, Settings > General > Usage > Redeem invite code. The code is free: never pay for an invite code.*

## Projetos (29)
| # | Projeto | Categoria | Status | Skill |
|---|---|---|---|---|
| 001 | [Triagem agêntica de vagas](PROJETOS/001-triagem-de-vagas/README.md) | Automação agêntica | Implementada (em operação; critério binário vigente desde 13/12/2026) | [SKILL.md](PROJETOS/001-triagem-de-vagas/SKILL.md) |
| 002 | [Monitoramento de imóveis para alugar e comprar](PROJETOS/002-monitoramento-de-imoveis/README.md) | Monitoramento | Implementada (atualização semanal) | [SKILL.md](PROJETOS/002-monitoramento-de-imoveis/SKILL.md) |
| 003 | [Concursos públicos e plano de estudos para a prova](PROJETOS/003-concursos-e-superplano/README.md) | Monitoramento + educação | Implementada (monitoramento e plano em uso; nenhuma inscrição feita pela automação) | [SKILL.md](PROJETOS/003-concursos-e-superplano/SKILL.md) |
| 004 | [Central de Monitoramento](PROJETOS/004-central-de-monitoramento/README.md) | Painel / observabilidade | Implementada (painel atualizado no menor intervalo das automações) | [SKILL.md](PROJETOS/004-central-de-monitoramento/SKILL.md) |
| 005 | [Instagram, YouTube e TikTok automático — marca de conteúdo sem aparecer na câmera](PROJETOS/005-industria-automatica/README.md) | Conteúdo / redes sociais | Implementada (publicação cruzada em Instagram, YouTube Shorts e TikTok com um pacote exato aprovado; métricas iniciais pequenas, sem conclusão de formato) | [SKILL.md](PROJETOS/005-industria-automatica/SKILL.md) |
| 006 | [Inventário de skills, ferramentas e plugins — pasta-ponte para o 008](PROJETOS/006-inventario-de-skills/README.md) | Catálogo / gestão | Pasta-ponte desde 18/12/2026 (fundida ao 008) | ponte (sem SKILL.md próprio) |
| 007 | [Coordenação do agente de IA — portão, risco, sequência e verificação](PROJETOS/007-sistema-operacional-do-agente/README.md) | Governança / método | Implementada (em medição com revisão datada) | [SKILL.md](PROJETOS/007-sistema-operacional-do-agente/SKILL.md) |
| 008 | [Biblioteca e inventário de skills, ferramentas e plugins](PROJETOS/008-biblioteca-de-skills/README.md) | Biblioteca | Implementada (4 skills integrais + 13 pontes para a fonte única; inventário absorvido do 006) | [SKILL.md](PROJETOS/008-biblioteca-de-skills/SKILL.md) |
| 009 | [Organização dos posts salvos do Instagram em coleções](PROJETOS/009-salvos-do-instagram/README.md) | Organização / redes sociais | Implementada parcialmente (maioria classificada via API; restante exige navegador logado) | [SKILL.md](PROJETOS/009-salvos-do-instagram/SKILL.md) |
| 010 | [Currículos e perfis profissionais coerentes com a realidade](PROJETOS/010-curriculos-e-perfis/README.md) | Carreira / método | Método implementado (documentos pessoais fora do repositório) | [SKILL.md](PROJETOS/010-curriculos-e-perfis/SKILL.md) |
| 011 | [Eficiência de token e validação](PROJETOS/011-eficiencia-de-token/README.md) | Método / medição | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/011-eficiencia-de-token/SKILL.md) |
| 012 | [Agente de Especificação — portão antes de executar tarefa com IA](PROJETOS/012-agente-de-especificacao/README.md) | Governança / método | Publicado em 16/12/2026 (em medição) | [SKILL.md](PROJETOS/012-agente-de-especificacao/SKILL.md) |
| 013 | [Retenção de conhecimento](PROJETOS/013-retencao-de-conhecimento/README.md) | Aprendizagem / memória | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/013-retencao-de-conhecimento/SKILL.md) |
| 014 | [Engenharia reversa de vídeo e controle de qualidade de vídeos curtos](PROJETOS/014-engenharia-reversa-de-video-e-qa/README.md) | Vídeo / qualidade | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/014-engenharia-reversa-de-video-e-qa/SKILL.md) |
| 015 | [Organização de conversas por frente](PROJETOS/015-organizacao-de-conversas/README.md) | Organização / método | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/015-organizacao-de-conversas/SKILL.md) |
| 016 | [Universidade Digital — curadoria de cursos gratuitos online](PROJETOS/016-academia-de-desenvolvimento/README.md) | Curadoria / educação | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/016-academia-de-desenvolvimento/SKILL.md) |
| 017 | [Ferramentas complementares de produção e automação — skills avulsas reunidas num projeto só](PROJETOS/017-ferramentas-complementares/README.md) | Agregador / roteamento | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/017-ferramentas-complementares/SKILL.md) |
| 018 | [Organização de projetos grandes com checklist autorizado pelo dono](PROJETOS/018-checklist-por-projeto/README.md) | Gestão de projeto / método | Publicado em 17/12/2026 | [SKILL.md](PROJETOS/018-checklist-por-projeto/SKILL.md) |
| 019 | [Vigia de estado — o vidro no vértice do L](PROJETOS/019-vigia-de-estado/README.md) | Automação local / observabilidade | Publicado em 17/12/2026 | [SKILL.md](PROJETOS/019-vigia-de-estado/SKILL.md) |
| 020 | [Script na frente, agente supervisiona](PROJETOS/020-script-na-frente-agente-supervisiona/README.md) | Governança / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/020-script-na-frente-agente-supervisiona/SKILL.md) |
| 021 | [Sobrecarga de coordenação: escada de correção](PROJETOS/021-sobrecarga-de-coordenacao/README.md) | Governança / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/021-sobrecarga-de-coordenacao/SKILL.md) |
| 022 | [Protocolo de verificação e estado externo](PROJETOS/022-protocolo-de-verificacao/README.md) | Governança / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/022-protocolo-de-verificacao/SKILL.md) |
| 023 | [Superfície nova entra sozinha e auditoria letra por letra](PROJETOS/023-superficie-nova-e-auditoria/README.md) | Governança / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/023-superficie-nova-e-auditoria/SKILL.md) |
| 024 | [Auditoria de qualidade de repositório por lotes — padrão perfeito](PROJETOS/024-auditoria-padrao-perfeito/README.md) | Governança / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/024-auditoria-padrao-perfeito/SKILL.md) |
| 025 | [Estilo do dono: skill genérica sanitizada](PROJETOS/025-estilo-do-dono/README.md) | Conteúdo / método | Publicado em 18/12/2026 | [SKILL.md](PROJETOS/025-estilo-do-dono/SKILL.md) |
| 026 | [Auditor antes do pronto — quem faz não declara pronto sozinho](PROJETOS/026-auditor-antes-do-pronto/README.md) | Governança / método | Publicado em 01/01/2027 | [SKILL.md](PROJETOS/026-auditor-antes-do-pronto/SKILL.md) |
| 027 | [Contexto em pastas — memória portátil do agente, com registro antes da entrega](PROJETOS/027-contexto-em-pastas/README.md) | Governança / método | Publicado em 01/01/2027 | [SKILL.md](PROJETOS/027-contexto-em-pastas/SKILL.md) |
| 028 | [Outbox antes do efeito externo — registrar a intenção para nunca duplicar nem perder](PROJETOS/028-outbox-antes-do-efeito/README.md) | Governança / método | Publicado em 01/01/2027 | [SKILL.md](PROJETOS/028-outbox-antes-do-efeito/SKILL.md) |
| 029 | [Radar de oportunidades com validação — coletar o quantificável e testar antes de dispersar](PROJETOS/029-radar-de-oportunidades/README.md) | Automação agêntica | Publicado em 01/01/2027 | [SKILL.md](PROJETOS/029-radar-de-oportunidades/SKILL.md) |

## Skills baixáveis da biblioteca (17)
Cada skill própria publicada como arquivo individual sanitizado em `PROJETOS/008-biblioteca-de-skills/SKILLS/` (catálogo em [CATALOGO.md](PROJETOS/008-biblioteca-de-skills/CATALOGO.md)):

[Agente de código OpenCode](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](PROJETOS/008-biblioteca-de-skills/SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](PROJETOS/008-biblioteca-de-skills/SKILLS/conto_narrado/SKILL.md) · [Currículo ATS Perfeito](PROJETOS/008-biblioteca-de-skills/SKILLS/curriculo_ats_perfeito/SKILL.md) · [Design Visual](PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](PROJETOS/008-biblioteca-de-skills/SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](PROJETOS/008-biblioteca-de-skills/SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis para alugar e comprar](PROJETOS/008-biblioteca-de-skills/SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](PROJETOS/008-biblioteca-de-skills/SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](PROJETOS/008-biblioteca-de-skills/SKILLS/video_qa_gate/SKILL.md)

## Como usar: prompt pronto e skill completa

Cada projeto ativo e cada skill integral da biblioteca tem um `PROMPT.md` ao lado do `SKILL.md` (pontes e pasta-ponte só redirecionam para a fonte única, onde mora o prompt vigente): baixe a skill, anexe ao seu agente de IA e cole a mensagem pronta, trocando os trechos entre colchetes pelos seus dados.

Quem quiser tudo de uma vez baixa [SKILL-COMPLETA/SKILL.md](SKILL-COMPLETA/SKILL.md), um único arquivo com 32 entradas integrais (as skills dos 28 projetos ativos + as 4 skills integrais da biblioteca 008) e apêndice das 13 pontes para a fonte única — a relação está declarada no cabeçalho da SKILL-COMPLETA, e usa o [prompt pronto](SKILL-COMPLETA/PROMPT.md) dizendo qual projeto executar primeiro. Arquivo único é conveniência de transporte, não vantagem de execução: para trabalhar, a skill individual do projeto é mais leve de ler e de conferir. A skill integrada de vagas e currículo ATS não vira entrada extra da SKILL-COMPLETA, porque os dois módulos dela já são entradas integrais (projeto 001 e Currículo ATS Perfeito); o documento integrado mora junto ao projeto 001.

## Exemplo de uso preenchido (fictício)

Uma pessoa fictícia, dona de uma papelaria, quer parar de perder encomenda por falta de aviso. Ela escolhe o projeto 004 (Central de Monitoramento), baixa `PROJETOS/004-central-de-monitoramento/SKILL.md`, anexa ao agente dela e cola o prompt do projeto já preenchido: objetivo "painel único das minhas 3 automações", contexto "loja de papelaria, pedidos por formulário e planilha", limites "não enviar mensagem a cliente nem gastar sem minha aprovação" e critério de pronto "painel com as 3 automações, última execução e próximo disparo de cada uma, conferido contra as fontes". O agente faz a entrevista de adaptação da skill antes de executar, registra as respostas na configuração dela e só então monta o painel. Resultado esperado: ela responde "está tudo rodando?" olhando um lugar só, com data e evidência — e o que o painel não sabe aparece como "não verificado", nunca como "tudo bem". Nenhum dado dessa pessoa existe: o exemplo só mostra o formato do pedido e do resultado.

## Como funciona por dentro (técnico)

Cada projeto é um método documentado, não um programa instalado: a `SKILL.md` é a instrução autossuficiente (entrevista de adaptação, passo a passo, portões de aprovação, exemplo preenchido fictício, limites e privacidade), e os arquivos ao lado detalham o mesmo método por ângulo — `WORKFLOW.md` (fluxo com entrada e saída por etapa), `PROMPT.md` (mensagem pronta com placeholders), `CONFIG.example.yaml` (configuração comentada, só com placeholders e padrões seguros), `TEMPLATES/registro.md` (modelo de registro com exemplo), `CHECKLISTS/pronto-quando.md` (critério verificável item a item), `ANALISE/METODOLOGIA.md` (o que medir, com denominador), `TESTES.md` (roteiro executável, distinto de resultado medido), `LIMITACOES.md` (o que o método não promete, com caso concreto) e `PRIVACIDADE.md` (o que nunca entra em arquivo público). São 11 arquivos por projeto ativo, com extras declarados onde existem: a biblioteca 008 tem catálogo e 17 entradas individuais (4 integrais + 13 pontes); a pasta 006 é ponte com só o README, exceção declarada, o projeto 011 tem estudo de caso e medição próprios, o 017 agrega 8 skills individuais, os projetos 019, 020 e 028 trazem um script modelo comentado cada um (o do 028 é o modelo executável do outbox) e os projetos 001 e 002 trazem código executável sanitizado com testes e exemplo fictício (pontuação/dedup/dashboard/gráficos na triagem de vagas; validador de custo total no monitoramento de imóveis), incluindo medição real apenas agregada e datada, sem dado específico de operação, e o 001 traz ainda a skill completa integrada de vagas com currículo ATS, o prompt pronto dela e o esperado e o dashboard agregado da base vigente em arquivos extras declarados. A contagem conferida na árvore do repositório em 01/01/2027 é de 28 projetos ativos + 1 pasta-ponte e 362 arquivos dentro das pastas numeradas (363 sob `PROJETOS/` incluindo a vitrine), incluindo 53 `SKILL.md`.

O mecanismo de confiança é o mesmo em todos: regra fixa vira conferência mecânica quando dá (contar, comparar, validar estrutura); julgamento fica com o agente e com o dono; ação externa relevante (gastar, publicar, enviar em nome de alguém, apagar) passa por aprovação específica; e quem executa não é quem verifica o próprio trabalho antes de declarar pronto.

## Limites honestos

- Baixar uma skill não instala automação nenhuma: sem conector, agendamento ou acesso às suas contas, o agente trabalha com o que você fornecer (links, exportações, listas) e declara o que ficou sem verificar. Caso concreto: a triagem de vagas sem acesso a um portal registra o bloqueio daquele portal e segue nos outros — não finge candidatura enviada.
- Método documentado não é resultado garantido: os exemplos preenchidos são fictícios e declarados, e número de operação real de quem usa fica no registro privado de cada um, não neste repositório.
- Status na tabela acima é o estado registrado nas vitrines, com data onde ela importa; o estado vivo de cada projeto (o que rodou, quando, com que resultado) fica nos registros de quem opera, e a pasta do projeto é a fonte do método.
- O código executável das duas primeiras automações vive hoje, sanitizado e com testes, dentro dos projetos 001 e 002 em `PROJETOS/`; registro real de operação não entra na árvore atual, só medição agregada e datada.

## Migração em andamento
- Nenhum: os 10 projetos marcados originalmente foram migrados e, em 16/12/2026, entraram os projetos 011–017 e, em 17/12/2026, os projetos 018 e 019 e, em 18/12/2026, os projetos 020, 021, 022, 023, 024 e 025, totalizando 25 pastas em `PROJETOS/`; em 18/12/2026 o 006 foi fundido ao 008 e virou pasta-ponte, ficando 24 projetos ativos + 1 ponte; em 01/01/2027 entraram os projetos 026, 027, 028 e 029, totalizando 29 pastas e 28 projetos ativos + 1 ponte.

## Estrutura
- `PROJETOS/NNN-nome/` — cada projeto com `SKILL.md`, README, workflow, prompt, configuração de exemplo, templates, checklists, análise, testes, limitações e privacidade.
- Código executável com testes dentro de `PROJETOS/001-triagem-de-vagas/scripts/` e `PROJETOS/002-monitoramento-de-imoveis/scripts/`, com dados de exemplo fictícios.
- `CATÁLOGO.md`, `ÍNDICE.md`, `DASHBOARD.md`, `CHANGELOG.md` — catálogo, navegação, painel e histórico.
- `CERTIFICADOS/` — projeto reproduzível de organização de certificados e cursos ao longo do tempo, sem dados pessoais.
- `SKILL-COMPLETA/` — as 32 entradas integrais (28 projetos ativos + 4 skills integrais da biblioteca) e o apêndice das 13 pontes num arquivo só, com prompt pronto.
- `CONECTORES/`, `GUIAS/`, `MODELOS/`, `PADRÕES/` — documentação de apoio: como documentar conectores, guias de uso e implementação, modelos de ficha/prompt/testes e padrões de honestidade e privacidade.
- `scripts/validar_projetos.py` e `.github/workflows/validate.yml` — validador de estrutura, contagens das vitrines e cópias por hash, executado na CI em todo push e pull request, com job de links externos das vitrines via Lychee (detalhes e evidência datada em [PROJETOS/README.md](PROJETOS/README.md)).

## Regras e privacidade
- Nada de dado pessoal desnecessário, credencial ou documento neste repositório público: exemplo é fictício e declarado, configuração é placeholder, e biografia também é dado pessoal — não entra nem disfarçada de exemplo.
- Nenhum resultado, métrica ou teste é afirmado sem evidência; limite é declarado, e ausência de dado aparece como "não informado" ou "não verificado", nunca como zero nem como sucesso.
- Quem faz não verifica: trabalho publicado aqui fecha com verificação independente por leitura de volta antes de ser declarado pronto.
- Gastar qualquer valor e decisão comercial ou sensível são sempre do dono; nenhuma skill deste repositório autoriza isso por conta própria.
- "PARAR TUDO" suspende execuções e agendamentos do responsável.

## Verificar em 5 minutos (código executável)
```bash
python3 "PROJETOS/001-triagem-de-vagas/scripts/pontuacao.py" --check
python3 "PROJETOS/001-triagem-de-vagas/scripts/gerar_dashboard.py" --check
python3 "PROJETOS/001-triagem-de-vagas/scripts/gerar_graficos.py" --check
python3 "PROJETOS/002-monitoramento-de-imoveis/scripts/validar_imoveis.py" --check
python3 -m unittest discover -s "PROJETOS/001-triagem-de-vagas/scripts" -p "test_*.py" -v
python3 -m unittest discover -s "PROJETOS/002-monitoramento-de-imoveis/scripts" -p "test_*.py" -v
python3 scripts/validar_projetos.py --check
```

## Instalação assistida — triagem de vagas + currículo ATS (opcional, paga)

**Todo o material deste repositório é gratuito, inclusive o projeto 001 de triagem de vagas. A montagem, para quem não quer montar sozinho, custa R$ 200.**

O primeiro produto com instalação assistida é o de busca de emprego, no repositório [auto-apply-jobs-agent](https://github.com/GabrielBranquinho/auto-apply-jobs-agent): currículo pronto para os sistemas de triagem das empresas (ATS), montado a partir da experiência real da pessoa e aprovado por ela; sistema de triagem rodando todo dia nos portais combinados, lendo cada anúncio por completo e candidatando só nas vagas que passarem em todos os critérios que a pessoa definiu; e, ao fim de cada rodada, a lista numerada "FALTA VOCÊ FAZER" com a ação exata que só a pessoa pode fazer. Instalação presencial em Santa Cruz, Campo Grande e Zona Oeste do Rio de Janeiro, ou por videochamada guiada, sempre na conta e no Muse da própria pessoa — senha quem digita é só ela, nunca é pedida. Preço fechado de **R$ 200**, metade ao agendar e metade quando estiver rodando. Sem promessa de emprego, entrevista ou resposta de recrutador: o que se entrega é a automação instalada, configurada e funcionando, com registro conferível.

Oferta completa, com exemplo preenchido do que a pessoa recebe, para quem é e para quem não é, passo a passo, limites honestos e prova com número e data: **[OFERTA.md](https://github.com/GabrielBranquinho/auto-apply-jobs-agent/blob/main/OFERTA.md)**. Para pedir, preencha o [formulário de pedido](https://docs.google.com/forms/d/e/1FAIpQLScbCjWa_DVqEIBafnHBY-TnWZ09UYUzYdCi786YPjpbmPSCHA/viewform) e deixe seu WhatsApp para retorno — o telefone do autor não fica público. Quem preferir montar sozinho continua com o material completo e gratuito, sem diferença de conteúdo.
