import os
import sqlite3
import pytest

TEST_DB = "test.db"


@pytest.fixture(scope="function")
def db_connection():

    os.environ["DATABASE_URL"] = TEST_DB

    conn = sqlite3.connect(TEST_DB)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            estoque INTEGER,
            preco REAL
        )
    """)

    cursor.execute("""
        INSERT INTO produtos (nome, estoque, preco)
        VALUES
        ('Mouse Gamer', 10, 150.0),
        ('Produto Sem Estoque', 0, 50.0)
    """)

    conn.commit()

    yield conn

    conn.close()

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)