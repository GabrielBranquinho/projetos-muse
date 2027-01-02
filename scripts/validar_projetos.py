#!/usr/bin/env python3
"""Valida a estrutura e a coerência pública do repositório projetos-muse.

Verificações (somente biblioteca padrão, sem rede):
1. Cada pasta PROJETOS/NNN-*/ contém os 11 arquivos do padrão.
   Exceção declarada: pasta-ponte (006-inventario-de-skills, fundida ao
   008 em 18/12/2026) contém só README.md de redirecionamento.
2. Todo SKILL.md sob PROJETOS/ (projeto e skills individuais) e o
   SKILL-COMPLETA/SKILL.md têm frontmatter com name e description.
3. Links internos relativos em todo arquivo .md do repositório
   (vitrines da raiz, SKILL-COMPLETA, pastas de apoio e PROJETOS/)
   apontam para arquivos ou pastas existentes, e âncora (#fragmento)
   aponta para um título existente no arquivo de destino (slug no
   formato do GitHub). Link externo não é buscado aqui: quem confere
   URL externa é o job de links (Lychee) do workflow de CI.
4. Nenhum arquivo de texto do repositório contém padrões proibidos
   óbvios: CPF formatado, telefone brasileiro formatado, caminho
   local absoluto de home ou caminho de workspace pessoal. Este
   próprio script é a exceção declarada, porque ele nomeia os
   padrões que procura.
5. Contagens afirmadas nas vitrines (README.md, CATÁLOGO.md,
   ÍNDICE.md, DASHBOARD.md, PROJETOS/README.md e
   SKILL-COMPLETA/PROMPT.md) batem com a árvore: pastas, projetos
   ativos, pasta-ponte, arquivos nas pastas numeradas e sob
   PROJETOS/, SKILL.md sob PROJETOS/, entradas da biblioteca 008
   (integrais + pontes) e entradas integrais da SKILL-COMPLETA.
   Linha histórica declarada fica fora desta conferência: a de
   migração (a que diz "totalizando" com o total da época), a que
   começa com "Histórico" (saída registrada com data); a
   contagem vigente é conferida nas demais afirmações. Padrão de
   contagem que não encontra nenhuma afirmação é falha: vitrine
   reescrita não desliga a conferência em silêncio.
6. Cópias do mesmo conteúdo conferidas por hash (sha256 do texto
   normalizado, com links relativos resolvidos para o caminho no
   repositório, porque a cópia mora em outra pasta e o link muda de
   prefixo sem mudar de destino):
   - cada entrada da SKILL-COMPLETA é idêntica, após normalização,
     ao SKILL.md de origem declarado no marcador da entrada;
   - o índice da SKILL-COMPLETA lista as mesmas origens;
   - cada ponte da biblioteca 008 é um arquivo curto de
     redirecionamento que aponta para a fonte única, e o apêndice
     da SKILL-COMPLETA lista ponte e fonte de todas elas;
   - nome de skill repetido sob PROJETOS/ só passa se todas as
     cópias menos uma forem pontes para a fonte única integral:
     duas cópias integrais com o mesmo nome são divergência
     esperando acontecer e reprovam.
   A SKILL-INTEGRADA-ATS do projeto 001 fica fora do hash,
   declarado: ela é uma integração reescrita dos dois módulos, não
   cópia literal de nenhum deles.
7. O código de convite aparece exatamente uma vez no README raiz
   (só no rodapé de apoio, nunca repetido pelo texto).

Uso: python3 scripts/validar_projetos.py [--check]
Sai com código 0 se tudo passar, 1 se houver qualquer falha.
"""

import hashlib
import os
import posixpath
import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

ARQUIVOS_PADRAO = [
    "SKILL.md",
    "README.md",
    "WORKFLOW.md",
    "PROMPT.md",
    "CONFIG.example.yaml",
    "TEMPLATES/registro.md",
    "CHECKLISTS/pronto-quando.md",
    "ANALISE/METODOLOGIA.md",
    "TESTES.md",
    "LIMITACOES.md",
    "PRIVACIDADE.md",
]

PADROES_PROIBIDOS = [
    ("CPF formatado", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("telefone brasileiro formatado",
     re.compile(r"\(\d{2}\)\s?9?\d{4}-\d{4}\b|\b\d{2}\s9\d{4}-\d{4}\b")),
    ("caminho local absoluto", re.compile(r"/home/[^\s)\]\"']+")),
    ("caminho de workspace pessoal", re.compile(r"~/workspace\b")),
]

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
PASTA_PROJETO_RE = re.compile(r"^\d{3}-")
ENTRADA_RE = re.compile(r"<!-- Entrada (\d+) de (\d+) · Origem: ([^ ]+) -->")
MARCA_PONTE = "description: Ponte de referência"

# Pastas-ponte: redirecionamento declarado, só README.md (fusão 006+008
# em 18/12/2026). Qualquer outra pasta NNN-* segue o padrão de 11 arquivos.
PASTAS_PONTE = {"006-inventario-de-skills"}

# Vitrines cujas contagens são conferidas contra a árvore.
VITRINES = [
    "README.md",
    "CATÁLOGO.md",
    "ÍNDICE.md",
    "DASHBOARD.md",
    "PROJETOS/README.md",
    "SKILL-COMPLETA/PROMPT.md",
]

# (chave da contagem derivada da árvore, padrão da afirmação na vitrine)
PADROES_CONTAGEM = [
    ("ativos", re.compile(r"(\d+) projetos ativos")),
    ("ativos", re.compile(r"(\d+) ativos \+ 1 (?:pasta-)?ponte")),
    ("pastas", re.compile(r"^## Projetos \((\d+)\)", re.MULTILINE)),
    ("pastas", re.compile(r"Total de projetos em `PROJETOS/`: (\d+)")),
    ("pastas", re.compile(r"precisam ser (\d+), de 001")),
    ("pastas", re.compile(r"dentro das (\d+) pastas")),
    ("integrais_total", re.compile(r"(\d+) entradas integrais")),
    ("integrais_total", re.compile(r"SKILL-COMPLETA com (\d+) integrais")),
    ("biblioteca_total",
     re.compile(r"Skills baixáveis (?:da biblioteca|publicadas) \((\d+)\)")),
    ("biblioteca_total", re.compile(r"(\d+) entradas (?:da biblioteca|individuais)")),
    ("biblioteca_total", re.compile(r"biblioteca 008: (\d+)")),
    ("biblioteca_integrais", re.compile(r"\((\d+) integrais \+")),
    ("biblioteca_integrais",
     re.compile(r"(\d+) (?:skills )?integrais da biblioteca")),
    ("biblioteca_integrais", re.compile(r"\+ (\d+) da biblioteca")),
    ("pontes", re.compile(r"(\d+) pontes")),
    ("arquivos_numeradas",
     re.compile(r"(\d+) arquivos dentro das pastas numeradas")),
    ("arquivos_numeradas",
     re.compile(r"Arquivos dentro das pastas numeradas de projeto: (\d+)")),
    ("arquivos_numeradas", re.compile(r"(\d+) arquivos nas pastas numeradas")),
    ("arquivos_projetos", re.compile(r"\((\d+) sob `?PROJETOS")),
    ("skill_md_projetos", re.compile(r"(\d+) `SKILL\.md`")),
]


def frontmatter_ok(texto):
    if not texto.startswith("---\n"):
        return False
    fim = texto.find("\n---", 4)
    if fim == -1:
        return False
    bloco = texto[4:fim]
    tem_nome = re.search(r"^name:\s*\S", bloco, re.MULTILINE)
    tem_desc = re.search(r"^description:\s*\S", bloco, re.MULTILINE)
    return bool(tem_nome and tem_desc)


def nome_skill(texto):
    if not texto.startswith("---\n"):
        return None
    fim = texto.find("\n---", 4)
    if fim == -1:
        return None
    achado = re.search(r"^name:\s*(\S+)\s*$", texto[4:fim], re.MULTILINE)
    return achado.group(1) if achado else None


def sem_blocos_codigo(texto):
    return re.sub(r"```.*?```", "", texto, flags=re.DOTALL)


def slug_github(titulo):
    titulo = titulo.strip().lower()
    titulo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo)
    titulo = titulo.replace("`", "")
    saida = []
    for caractere in titulo:
        if caractere == " ":
            saida.append("-")
        elif caractere in "-_":
            saida.append(caractere)
        elif unicodedata.category(caractere)[0] in "LMN":
            saida.append(caractere)
    return "".join(saida)


def ancoras_do_texto(texto):
    ancoras = set()
    vistos = {}
    for linha in sem_blocos_codigo(texto).splitlines():
        achado = re.match(r"#{1,6}\s+(.*\S)\s*$", linha)
        if not achado:
            continue
        slug = slug_github(achado.group(1))
        repeticoes = vistos.get(slug, 0)
        vistos[slug] = repeticoes + 1
        ancoras.add(slug if repeticoes == 0 else f"{slug}-{repeticoes}")
    return ancoras


def normalizar_copia(texto, pasta_relativa):
    """Texto da cópia com links relativos resolvidos no repositório.

    A mesma skill em outra pasta escreve o mesmo destino com outro
    prefixo (../, ../../). Resolvendo cada destino relativo a partir
    da pasta do arquivo, cópia fiel e fonte produzem o mesmo texto e
    o mesmo hash; divergência de conteúdo muda o hash.
    """
    def resolver(achado):
        destino = achado.group(1)
        if destino.startswith(("http://", "https://", "mailto:", "#")):
            return achado.group(0)
        caminho, separador, fragmento = destino.partition("#")
        if not caminho:
            return achado.group(0)
        resolvido = posixpath.normpath(
            posixpath.join(pasta_relativa, caminho)
        ) if pasta_relativa else posixpath.normpath(caminho)
        return f"]({resolvido}{separador}{fragmento})"

    return LINK_RE.sub(resolver, texto).strip()


def hash_copia(texto, pasta_relativa):
    normalizado = normalizar_copia(texto, pasta_relativa)
    return hashlib.sha256(normalizado.encode("utf-8")).hexdigest()


def main():
    raiz = Path(__file__).resolve().parent.parent
    projetos = raiz / "PROJETOS"
    falhas = []

    if not projetos.is_dir():
        print(f"FALHA: pasta PROJETOS não encontrada em {raiz}")
        return 1

    pastas = sorted(
        p for p in projetos.iterdir()
        if p.is_dir() and PASTA_PROJETO_RE.match(p.name)
    )
    if not pastas:
        falhas.append("nenhuma pasta PROJETOS/NNN-*/ encontrada")

    # 1. Arquivos do padrão por projeto (pasta-ponte: só README.md)
    for pasta in pastas:
        if pasta.name in PASTAS_PONTE:
            if not (pasta / "README.md").is_file():
                falhas.append(f"{pasta.name}: pasta-ponte sem README.md")
            continue
        for rel in ARQUIVOS_PADRAO:
            if not (pasta / rel).is_file():
                falhas.append(f"{pasta.name}: falta {rel}")

    # Árvore inteira (sem .git): texto lido uma vez, reusado abaixo.
    arquivos_repo = sorted(
        p for p in raiz.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(raiz).parts
    )
    textos = {}
    nao_texto = 0
    for arq in arquivos_repo:
        try:
            textos[arq] = arq.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            nao_texto += 1

    arquivos_projetos = [p for p in arquivos_repo if projetos in p.parents]
    arquivos_numeradas = [
        p for p in arquivos_projetos
        if PASTA_PROJETO_RE.match(p.relative_to(projetos).parts[0])
    ]
    skills_projetos = [p for p in arquivos_projetos if p.name == "SKILL.md"]

    # 2. Frontmatter dos SKILL.md
    skill_completa = raiz / "SKILL-COMPLETA" / "SKILL.md"
    for arq in skills_projetos + [skill_completa]:
        if arq in textos and not frontmatter_ok(textos[arq]):
            falhas.append(
                f"{arq.relative_to(raiz)}: SKILL.md sem frontmatter "
                "com name e description"
            )

    # 3. Links internos e âncoras em todo .md do repositório
    links_conferidos = 0
    ancoras_conferidas = 0
    links_externos = 0
    cache_ancoras = {}
    for arq in arquivos_repo:
        if arq.suffix != ".md" or arq not in textos:
            continue
        for bruto in LINK_RE.findall(textos[arq]):
            if bruto.startswith(("http://", "https://", "mailto:")):
                links_externos += 1
                continue
            caminho_bruto, _, fragmento = bruto.partition("#")
            destino = urllib.parse.unquote(caminho_bruto)
            alvo = Path(os.path.normpath(arq.parent / destino)) if destino else arq
            links_conferidos += 1
            if not alvo.exists():
                falhas.append(
                    f"{arq.relative_to(raiz)}: link quebrado -> {bruto}"
                )
                continue
            if fragmento and alvo.is_file() and alvo.suffix == ".md":
                ancoras_conferidas += 1
                if alvo not in cache_ancoras:
                    cache_ancoras[alvo] = ancoras_do_texto(
                        textos.get(alvo, "")
                    )
                if urllib.parse.unquote(fragmento) not in cache_ancoras[alvo]:
                    falhas.append(
                        f"{arq.relative_to(raiz)}: âncora inexistente "
                        f"-> {bruto}"
                    )

    # 4. Padrões proibidos (exceção declarada: este script)
    este_script = Path(__file__).resolve()
    for arq, texto in textos.items():
        if arq.resolve() == este_script:
            continue
        for nome, padrao in PADROES_PROIBIDOS:
            achado = padrao.search(texto)
            if achado:
                falhas.append(
                    f"{arq.relative_to(raiz)}: padrão proibido "
                    f"({nome}): {achado.group(0)!r}"
                )

    # Contagens derivadas da árvore (fonte das afirmações das vitrines)
    pasta_biblioteca = projetos / "008-biblioteca-de-skills" / "SKILLS"
    entradas_biblioteca = sorted(
        p / "SKILL.md" for p in pasta_biblioteca.iterdir()
        if (p / "SKILL.md").is_file()
    ) if pasta_biblioteca.is_dir() else []
    pontes_biblioteca = [
        p for p in entradas_biblioteca
        if MARCA_PONTE in textos.get(p, "")
    ]
    contagens = {
        "pastas": len(pastas),
        "ativos": len([p for p in pastas if p.name not in PASTAS_PONTE]),
        "arquivos_numeradas": len(arquivos_numeradas),
        "arquivos_projetos": len(arquivos_projetos),
        "skill_md_projetos": len(skills_projetos),
        "biblioteca_total": len(entradas_biblioteca),
        "pontes": len(pontes_biblioteca),
        "biblioteca_integrais": len(entradas_biblioteca)
        - len(pontes_biblioteca),
    }
    contagens["integrais_total"] = (
        contagens["ativos"] + contagens["biblioteca_integrais"]
    )

    # 5. Contagens afirmadas nas vitrines
    afirmacoes = 0
    padroes_usados = set()
    for rel in VITRINES:
        vitrine = raiz / rel
        if not vitrine.is_file():
            falhas.append(f"vitrine não encontrada: {rel}")
            continue
        for numero_linha, linha in enumerate(
            textos.get(vitrine, "").splitlines(), 1
        ):
            if "totalizando" in linha or linha.startswith("Histórico"):
                continue  # linha histórica declarada, ver docstring
            for indice, (chave, padrao) in enumerate(PADROES_CONTAGEM):
                for achado in padrao.finditer(linha):
                    afirmacoes += 1
                    padroes_usados.add(indice)
                    afirmado = int(achado.group(1))
                    if afirmado != contagens[chave]:
                        falhas.append(
                            f"{rel}:{numero_linha}: contagem de {chave} "
                            f"afirma {afirmado}, árvore tem "
                            f"{contagens[chave]}"
                        )
    for indice, (chave, padrao) in enumerate(PADROES_CONTAGEM):
        if indice not in padroes_usados:
            falhas.append(
                f"padrão de contagem sem nenhuma afirmação nas vitrines "
                f"({chave}: {padrao.pattern!r}); a conferência não pode "
                "desligar em silêncio"
            )

    # 6. Cópias conferidas por hash
    copias_conferidas = 0
    texto_completa = textos.get(skill_completa, "")
    marcadores = list(ENTRADA_RE.finditer(texto_completa))
    if len(marcadores) != contagens["integrais_total"]:
        falhas.append(
            f"SKILL-COMPLETA: {len(marcadores)} entradas marcadas, "
            f"esperado {contagens['integrais_total']} "
            "(ativos + integrais da biblioteca)"
        )
    origens = []
    for posicao, marcador in enumerate(marcadores):
        numero, total, origem = (
            int(marcador.group(1)),
            int(marcador.group(2)),
            marcador.group(3),
        )
        origens.append(origem)
        if numero != posicao + 1 or total != len(marcadores):
            falhas.append(
                f"SKILL-COMPLETA: marcador fora de sequência "
                f"({numero} de {total} na posição {posicao + 1})"
            )
        fim = (
            marcadores[posicao + 1].start()
            if posicao + 1 < len(marcadores)
            else len(texto_completa)
        )
        trecho = texto_completa[marcador.end():fim]
        trecho = trecho.split("\n## Apêndice")[0].strip()
        if trecho.endswith("---"):
            trecho = trecho[: -len("---")].strip()
        fonte = raiz / origem
        if fonte not in textos:
            falhas.append(f"SKILL-COMPLETA: origem inexistente {origem}")
            continue
        copias_conferidas += 1
        hash_entrada = hash_copia(trecho, "SKILL-COMPLETA")
        hash_fonte = hash_copia(
            textos[fonte], posixpath.dirname(origem)
        )
        if hash_entrada != hash_fonte:
            falhas.append(
                f"SKILL-COMPLETA entrada {numero} divergente da fonte "
                f"{origem} (hash da cópia {hash_entrada[:12]}, "
                f"hash da fonte {hash_fonte[:12]}); regenere a cópia "
                "a partir da fonte, nunca o contrário"
            )
    if len(set(origens)) != len(origens):
        falhas.append("SKILL-COMPLETA: origem repetida no índice de entradas")

    # Índice da SKILL-COMPLETA lista as mesmas origens dos marcadores
    cabecalho = texto_completa.split("## Pontes e duplicidade")[0]
    origens_indice = re.findall(
        r"^\| \d+ \| [^|]+ \| [^|]+ \| \[[^\]]+\]\(\.\./([^)]+)\) \|",
        cabecalho,
        re.MULTILINE,
    )
    if origens_indice != origens:
        falhas.append(
            "SKILL-COMPLETA: índice do cabeçalho não lista as mesmas "
            "origens, na mesma ordem, que os marcadores de entrada"
        )

    # Pontes da biblioteca e apêndice da SKILL-COMPLETA
    apendice = texto_completa.split("## Apêndice", 1)[-1]
    linhas_apendice = re.findall(
        r"^\| \[[^\]]+\]\(\.\./([^)]+)\) \| \[[^\]]+\]\(\.\./([^)]+)\) \|",
        apendice,
        re.MULTILINE,
    )
    if len(linhas_apendice) != contagens["pontes"]:
        falhas.append(
            f"SKILL-COMPLETA: apêndice lista {len(linhas_apendice)} "
            f"pontes, biblioteca tem {contagens['pontes']}"
        )
    pontes_no_apendice = set()
    for ponte_rel, fonte_rel in linhas_apendice:
        pontes_no_apendice.add(ponte_rel)
        ponte = raiz / ponte_rel
        fonte = raiz / fonte_rel
        if ponte not in textos or MARCA_PONTE not in textos.get(ponte, ""):
            falhas.append(
                f"apêndice: {ponte_rel} não é ponte curta declarada"
            )
            continue
        destinos_ponte = {
            posixpath.normpath(
                posixpath.join(posixpath.dirname(ponte_rel), destino)
            )
            for destino in LINK_RE.findall(textos[ponte])
            if not destino.startswith(("http://", "https://", "mailto:"))
        }
        if fonte_rel not in destinos_ponte:
            falhas.append(
                f"ponte {ponte_rel} não aponta para a fonte única "
                f"{fonte_rel} declarada no apêndice"
            )
        if fonte not in textos or MARCA_PONTE in textos.get(fonte, ""):
            falhas.append(
                f"apêndice: fonte única {fonte_rel} inexistente ou "
                "também é ponte"
            )
    for ponte in pontes_biblioteca:
        if ponte.relative_to(raiz).as_posix() not in pontes_no_apendice:
            falhas.append(
                f"ponte {ponte.relative_to(raiz)} fora do apêndice "
                "da SKILL-COMPLETA"
            )

    # Nome de skill repetido: só uma cópia integral, resto é ponte
    por_nome = {}
    for arq in skills_projetos:
        nome = nome_skill(textos.get(arq, ""))
        if nome:
            por_nome.setdefault(nome, []).append(arq)
    for nome, arquivos in sorted(por_nome.items()):
        if len(arquivos) < 2:
            continue
        integrais = [
            a for a in arquivos if MARCA_PONTE not in textos.get(a, "")
        ]
        if len(integrais) != 1:
            falhas.append(
                f"skill {nome!r} com {len(integrais)} cópias integrais "
                f"({', '.join(a.relative_to(raiz).as_posix() for a in arquivos)}); "
                "fonte única integral e ponte nas demais, ou divergência "
                "sem acusação"
            )

    # 7. Código de convite exatamente uma vez no README raiz
    readme_raiz = textos.get(raiz / "README.md", "")
    if readme_raiz.count("59FREV") != 1:
        falhas.append(
            f"README.md: código de convite aparece "
            f"{readme_raiz.count('59FREV')} vez(es), esperado 1 "
            "(só no rodapé de apoio)"
        )

    print(f"Projetos conferidos: {len(pastas)}")
    print(f"Arquivos em PROJETOS: {len(arquivos_projetos)}")
    print(f"SKILL.md com frontmatter conferido: {len(skills_projetos)}")
    print(f"Links internos conferidos: {links_conferidos}")
    print(f"Âncoras conferidas: {ancoras_conferidas}")
    print(f"Links externos contados (conferidos pelo Lychee na CI): "
          f"{links_externos}")
    print(f"Contagens das vitrines conferidas: {afirmacoes} afirmações "
          f"contra {contagens}")
    print(f"Cópias da SKILL-COMPLETA conferidas por hash: "
          f"{copias_conferidas}")
    print(f"Pontes da biblioteca conferidas: {len(linhas_apendice)}")
    if nao_texto:
        print(f"Arquivos não-texto ignorados: {nao_texto}")
    if falhas:
        print(f"\n{len(falhas)} falha(s):")
        for falha in falhas:
            print(f"  - {falha}")
        return 1
    print("OK: estrutura, vitrines e cópias coerentes, sem padrões "
          "proibidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
