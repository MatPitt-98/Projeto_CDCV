"""Modelos e operações de persistência do CDCV."""

import sqlite3
from datetime import datetime, timezone


class Cliente:
    """Representa os dados de um cadastro de cliente."""

    def __init__(self, nome: str, cpf: str, data_nascimento: str, telefone: str, email: str) -> None:
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.telefone = telefone
        self.email = email


def inicializar_banco(caminho: str) -> None:
    banco = sqlite3.connect(caminho)
    try:
        banco.execute("""CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, cpf TEXT NOT NULL,
            data_nascimento TEXT NOT NULL, telefone TEXT NOT NULL, email TEXT NOT NULL,
            data_cadastro TEXT NOT NULL, data_atualizacao TEXT NOT NULL, status TEXT NOT NULL
        )""")
        banco.commit()
    finally:
        banco.close()


def salvar_cliente(cliente: Cliente, caminho: str) -> int:
    agora = datetime.now(timezone.utc).isoformat()
    banco = sqlite3.connect(caminho)
    try:
        cursor = banco.execute(
            """INSERT INTO clientes
            (nome, cpf, data_nascimento, telefone, email, data_cadastro, data_atualizacao, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (cliente.nome, cliente.cpf, cliente.data_nascimento, cliente.telefone, cliente.email, agora, agora, "ATIVO"),
        )
        banco.commit()
        return int(cursor.lastrowid)
    finally:
        banco.close()


def listar_clientes(caminho: str, busca: str = "") -> list[dict]:
    banco = sqlite3.connect(caminho)
    banco.row_factory = sqlite3.Row
    try:
        termo = f"%{busca.strip()}%"
        linhas = banco.execute(
            """SELECT id, nome, cpf, data_nascimento, telefone, email,
                      data_cadastro, data_atualizacao, status
               FROM clientes
               WHERE ? = '' OR CAST(id AS TEXT) LIKE ? OR nome LIKE ? OR cpf LIKE ? OR telefone LIKE ? OR email LIKE ?
               ORDER BY id DESC""",
            (busca.strip(), termo, termo, termo, termo, termo),
        ).fetchall()
        return [dict(linha) for linha in linhas]
    finally:
        banco.close()


def obter_cliente(cliente_id: int, caminho: str) -> dict | None:
    banco = sqlite3.connect(caminho)
    banco.row_factory = sqlite3.Row
    try:
        linha = banco.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,)).fetchone()
        return dict(linha) if linha else None
    finally:
        banco.close()


def atualizar_cliente(cliente_id: int, cliente: Cliente, caminho: str) -> bool:
    agora = datetime.now(timezone.utc).isoformat()
    banco = sqlite3.connect(caminho)
    try:
        cursor = banco.execute(
            """UPDATE clientes SET nome = ?, cpf = ?, data_nascimento = ?, telefone = ?,
               email = ?, data_atualizacao = ? WHERE id = ?""",
            (cliente.nome, cliente.cpf, cliente.data_nascimento, cliente.telefone, cliente.email, agora, cliente_id),
        )
        banco.commit()
        return cursor.rowcount == 1
    finally:
        banco.close()


def excluir_cliente(cliente_id: int, caminho: str) -> bool:
    banco = sqlite3.connect(caminho)
    try:
        cursor = banco.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
        banco.commit()
        return cursor.rowcount == 1
    finally:
        banco.close()
