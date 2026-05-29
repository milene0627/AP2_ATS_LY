from database import get_connection


def test_conexao_banco(db_connection):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM produtos")

    quantidade = cursor.fetchone()[0]

    conn.close()

    assert quantidade == 2