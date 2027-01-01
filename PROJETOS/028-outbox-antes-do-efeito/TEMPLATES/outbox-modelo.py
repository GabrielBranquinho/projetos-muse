#!/usr/bin/env python3
"""Outbox antes do efeito externo — modelo executável sanitizado.

O que é, em linguagem simples: antes de publicar, candidatar ou enviar
qualquer coisa, registre a intenção aqui com uma chave única. Depois do
efeito, confirme com a mesma chave. Se o processo cair no meio, o estado
gravado diz onde a linha parou, e a recuperação lê a superfície real em
vez de repetir no escuro.

Somente biblioteca padrão do Python 3.12. Um arquivo SQLite local guarda
as intenções; apagar o arquivo apaga o registro do período (arquive ao
desligar, nunca descarte em silêncio).

Estados: PENDENTE (seguro executar), EXECUTANDO (reivindicado),
CONFIRMADO (nunca repetir), INCERTO (não repetir sozinho; decisão com
evidência), FALHOU (caixa de mortos, com motivo).

Exemplo fictício de uso:

    caixa = Outbox("outbox-exemplo.db")
    chave = caixa.registrar("respostas", "responder", "comentario-X",
                            "texto fictício de resposta")
    if caixa.reivindicar(chave):
        # ... efeito externo aqui, uma vez só ...
        caixa.confirmar(chave)

Limites honestos: a recuperação depende de conseguir ler a superfície
para verificar se o efeito aconteceu. Onde não dá para ler, o estado
honesto é INCERTO. A chave nasce do conteúdo: repetir de propósito o
mesmo efeito exige conteúdo diferente (data, identificador da rodada).
"""

import hashlib
import sqlite3
import time

ESTADOS = ("PENDENTE", "EXECUTANDO", "CONFIRMADO", "INCERTO", "FALHOU")


def chave_idempotencia(frente, acao, alvo, conteudo):
    """Chave única nascida do conteúdo da intenção (hash)."""
    bruto = "\x1f".join([frente, acao, alvo, conteudo])
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()[:32]


class Outbox:
    def __init__(self, caminho, max_tentativas=3):
        self.max_tentativas = max_tentativas
        self.db = sqlite3.connect(caminho)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS intencoes ("
            " chave TEXT PRIMARY KEY, frente TEXT, acao TEXT, alvo TEXT,"
            " conteudo TEXT, estado TEXT, tentativas INTEGER DEFAULT 0,"
            " motivo TEXT, criado_em REAL, atualizado_em REAL)"
        )
        self.db.commit()

    def registrar(self, frente, acao, alvo, conteudo):
        """Registra a intenção antes do efeito; mesma intenção, um registro."""
        chave = chave_idempotencia(frente, acao, alvo, conteudo)
        agora = time.time()
        self.db.execute(
            "INSERT OR IGNORE INTO intencoes"
            " (chave, frente, acao, alvo, conteudo, estado, tentativas,"
            "  motivo, criado_em, atualizado_em)"
            " VALUES (?, ?, ?, ?, ?, 'PENDENTE', 0, NULL, ?, ?)",
            (chave, frente, acao, alvo, conteudo, agora, agora),
        )
        self.db.commit()
        return chave

    def estado(self, chave):
        linha = self.db.execute(
            "SELECT estado FROM intencoes WHERE chave = ?", (chave,)
        ).fetchone()
        return linha[0] if linha else None

    def reivindicar(self, chave):
        """Só de PENDENTE para EXECUTANDO, atomicamente. True se ganhou.

        Reivindicar de INCERTO ou FALHOU no caminho normal é proibido:
        foi esse o defeito que duplicava efeito após confirmação perdida.
        """
        cur = self.db.execute(
            "UPDATE intencoes SET estado = 'EXECUTANDO',"
            " tentativas = tentativas + 1, atualizado_em = ?"
            " WHERE chave = ? AND estado = 'PENDENTE'",
            (time.time(), chave),
        )
        self.db.commit()
        return cur.rowcount == 1

    def confirmar(self, chave):
        """Confirma o efeito feito; confere se a atualização pegou a linha."""
        cur = self.db.execute(
            "UPDATE intencoes SET estado = 'CONFIRMADO', atualizado_em = ?"
            " WHERE chave = ? AND estado IN ('EXECUTANDO', 'INCERTO')",
            (time.time(), chave),
        )
        self.db.commit()
        return cur.rowcount == 1

    def falhar(self, chave, motivo):
        """Erro definitivo ou tentativas estouradas: caixa de mortos."""
        cur = self.db.execute(
            "UPDATE intencoes SET estado = 'FALHOU', motivo = ?,"
            " atualizado_em = ? WHERE chave = ?"
            " AND estado IN ('EXECUTANDO', 'PENDENTE')",
            (motivo, time.time(), chave),
        )
        self.db.commit()
        return cur.rowcount == 1

    def recuperar(self, chave, verificador):
        """Recupera intenção presa lendo a superfície real.

        verificador(chave) devolve True (efeito existe lá), False (não
        existe) ou None (não deu para saber). Nunca repete sozinho a
        partir de INCERTO; devolve o estado resultante.
        """
        atual = self.estado(chave)
        if atual not in ("EXECUTANDO", "INCERTO"):
            return atual
        existe = verificador(chave)
        if existe is True:
            self.confirmar(chave)
        elif existe is False:
            tentativas = self.db.execute(
                "SELECT tentativas FROM intencoes WHERE chave = ?", (chave,)
            ).fetchone()[0]
            if tentativas >= self.max_tentativas:
                self.falhar(chave, "tentativas estouradas na recuperação")
            else:
                self.db.execute(
                    "UPDATE intencoes SET estado = 'PENDENTE',"
                    " atualizado_em = ? WHERE chave = ?"
                    " AND estado IN ('EXECUTANDO', 'INCERTO')",
                    (time.time(), chave),
                )
                self.db.commit()
        else:
            self.db.execute(
                "UPDATE intencoes SET estado = 'INCERTO', atualizado_em = ?"
                " WHERE chave = ? AND estado = 'EXECUTANDO'",
                (time.time(), chave),
            )
            self.db.commit()
        return self.estado(chave)
