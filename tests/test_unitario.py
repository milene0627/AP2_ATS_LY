from unittest.mock import Mock
from services.pedido_service import finalizar_compra


def test_compra_com_sucesso(db_connection):

    gateway_mock = Mock()

    gateway_mock.processar_pagamento.return_value = True

    resultado = finalizar_compra(1, gateway_mock)

    assert resultado == "Compra realizada com sucesso"


def test_produto_sem_estoque(db_connection):

    gateway_mock = Mock()

    gateway_mock.processar_pagamento.return_value = True

    try:
        finalizar_compra(2, gateway_mock)

    except Exception as e:
        assert str(e) == "Produto sem estoque"


def test_produto_inexistente(db_connection):

    gateway_mock = Mock()

    gateway_mock.processar_pagamento.return_value = True

    try:
        finalizar_compra(999, gateway_mock)

    except Exception as e:
        assert str(e) == "Produto não encontrado"


def test_falha_pagamento(db_connection):

    gateway_mock = Mock()

    gateway_mock.processar_pagamento.return_value = False

    try:
        finalizar_compra(1, gateway_mock)

    except Exception as e:
        assert str(e) == "Falha no pagamento"