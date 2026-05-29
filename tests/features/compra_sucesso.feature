Feature: Compra

  Scenario: Compra realizada com sucesso

    Given que existe um produto com estoque

    When o cliente realiza a compra

    Then o pedido deve ser finalizado com sucesso