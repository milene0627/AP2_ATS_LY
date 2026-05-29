from pytest_bdd import scenarios, given, when, then, parsers

scenarios("../features/compra_sucesso.feature")


@given("que existe um produto com estoque", target_fixture="produto")
def produto():

    return {
        "estoque": 10
    }


@when("o cliente realiza a compra")
def realizar_compra(produto):

    produto["estoque"] -= 1


@then("o pedido deve ser finalizado com sucesso")
def validar(produto):

    assert produto["estoque"] == 9