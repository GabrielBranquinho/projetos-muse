# Dashboard — Projetos Muse

Painel de contagens do repositório: quantos projetos existem, quantas skills baixáveis, o que está pendente de migração e quando estes números foram conferidos. Serve para responder "qual é o tamanho disto hoje?" com número contado na árvore, não com lembrança. Para escolher projeto, use o [CATÁLOGO.md](CATÁLOGO.md); para o caminho exato de cada arquivo, o [ÍNDICE.md](ÍNDICE.md).

## Números conferidos

- Projetos marcados para migração: 10
- Projetos migrados e verificados: 10
- Projetos publicados em 2026-12-16 (011–017): 7
- Projetos publicados em 2026-12-17 (018–019): 2
- Projetos publicados em 2026-12-18 (020–025): 6
- Projetos publicados em 2027-01-01 (026–029): 4
- Total de projetos em `PROJETOS/`: 29 (10 migrados + 7 + 2 + 6 + 4 = 29), sendo 28 ativos + 1 pasta-ponte
- Skills baixáveis da biblioteca 008: 17 (4 integrais + 13 pontes)
- Entradas da [SKILL-COMPLETA](SKILL-COMPLETA/SKILL.md): 32 integrais (28 projetos ativos + 4 skills integrais da biblioteca) + apêndice das 13 pontes para a fonte única, com a relação declarada no cabeçalho do arquivo
- Arquivos dentro das pastas numeradas de projeto: 362 (363 sob PROJETOS/ incluindo a vitrine), incluindo 53 `SKILL.md` (28 de projeto ativo + 17 entradas da biblioteca + 8 agregadas do 017; a pasta-ponte 006 tem só README)
- Migração pendente: 0
- Categorias (camada de leitura, pastas sem mover): **Automações** 001, 002, 003, 004, 005, 009, 010, 013, 015, 016, 018, 019, 029; **Ferramentas de produtividade e análise** 007, 008, 011, 012, 014, 017, 020, 021, 022, 023, 024, 025, 026, 027, 028; ponte 006. Detalhe no README.
- Última atualização: 2027-01-01 (fechamento da superanálise mensal: projetos 026–029 publicados, atualizações dos projetos 001, 004, 005, 012 e 014, esperado e dashboard agregado do 001 regenerados com a base nova; contagens conferidas na árvore nesta data: 28 ativos + 1 ponte, 362 arquivos nas pastas numeradas, 53 `SKILL.md`, SKILL-COMPLETA com 32 integrais + 13 pontes)
- Versão do repositório: 0.4.0 em desenvolvimento, ainda sem tag nem release própria; as releases existentes são v0.3.0 e v0.3.1 (2026-12-05)

Como ler: cada número acima tem denominador explícito. "32 entradas integrais" não significa 32 arquivos `SKILL.md` no repositório (são 53 sob `PROJETOS/`), e sim 32 entradas integrais do arquivo único, mais o apêndice das 13 pontes. Exemplo de leitura preenchido (fictício): uma pessoa avaliando se vale baixar tudo vê 28 projetos ativos e 32 entradas integrais, percebe que o arquivo único é grande e decide baixar só a skill do projeto que resolve o problema dela hoje, deixando a SKILL-COMPLETA como biblioteca de consulta. O painel cumpriu o papel se a decisão saiu de número contado, não de impressão de tamanho.

Limite do painel: ele conta estrutura publicada, não operação. Quantas vagas foram triadas, quantos imóveis mudaram de preço ou quantas visualizações um vídeo teve são números vivos de cada projeto e ficam nos registros de quem opera — este dashboard não inventa estatística nem copia número pessoal de operação para a vitrine.

## Projetos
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

## Skills baixáveis publicadas (17)
[Agente de código OpenCode](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](PROJETOS/008-biblioteca-de-skills/SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](PROJETOS/008-biblioteca-de-skills/SKILLS/conto_narrado/SKILL.md) · [Currículo ATS Perfeito](PROJETOS/008-biblioteca-de-skills/SKILLS/curriculo_ats_perfeito/SKILL.md) · [Design Visual](PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](PROJETOS/008-biblioteca-de-skills/SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](PROJETOS/008-biblioteca-de-skills/SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis para alugar e comprar](PROJETOS/008-biblioteca-de-skills/SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](PROJETOS/008-biblioteca-de-skills/SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](PROJETOS/008-biblioteca-de-skills/SKILLS/video_qa_gate/SKILL.md)

## Pendentes
- Nenhum de migração: os 10 projetos marcados foram migrados e os projetos 011–017 foram publicados em 2026-12-16, os projetos 018–019 foram publicados em 2026-12-17 e os projetos 020–025 foram publicados em 2026-12-18, totalizando 25 pastas; em 18/12/2026 o 006 virou pasta-ponte para o 008, ficando 24 projetos ativos + 1 ponte; em 01/01/2027 entraram 026–029, totalizando 29 pastas e 28 ativos + 1 ponte.
- O código executável das duas primeiras automações vive sanitizado nos projetos 001 e 002, com testes e medição real apenas agregada e datada; registro específico de operação não entra na árvore atual.
