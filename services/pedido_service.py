from database import get_connection


def finalizar_compra(produto_id, gateway_pagamento):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM produtos WHERE id = ?",
        (produto_id,)
    )

    produto = cursor.fetchone()

    if not produto:
        conn.close()
        raise Exception("Produto não encontrado")

    estoque = produto[2]

    if estoque <= 0:
        conn.close()
        raise Exception("Produto sem estoque")

    pagamento = gateway_pagamento.processar_pagamento()

    if not pagamento:
        conn.close()
        raise Exception("Falha no pagamento")

    novo_estoque = estoque - 1

    cursor.execute(
        "UPDATE produtos SET estoque = ? WHERE id = ?",
        (novo_estoque, produto_id)
    )

    conn.commit()
    conn.close()

    return "Compra realizada com sucesso"