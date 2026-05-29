import sqlite3
import os

DATABASE_URL = os.environ.get("DATABASE_URL", "geekstore.db")


def get_connection():
    conn = sqlite3.connect(DATABASE_URL)
    return conn


def criar_tabelas():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            estoque INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    """)

    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM produtos")

    quantidade = cursor.fetchone()[0]

    if quantidade == 0:
        cursor.execute("""
            INSERT INTO produtos (nome, estoque, preco)
            VALUES
            ('Mouse Gamer', 10, 150.0),
            ('Teclado Mecânico', 5, 300.0)
        """)

    conn.commit()
    conn.close()


criar_tabelas()