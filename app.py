from flask import Flask, jsonify, render_template, request
from services.pedido_service import finalizar_compra
from services.pagamento import GatewayPagamento
from database import get_connection

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/produtos", methods=["GET"])
def listar_produtos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    resultado = []

    for produto in produtos:
        resultado.append({
            "id": produto[0],
            "nome": produto[1],
            "estoque": produto[2],
            "preco": produto[3]
        })

    conn.close()

    return jsonify({"produtos": resultado})


@app.route("/comprar", methods=["POST"])
def comprar():

    data = request.json
    produto_id = data.get("produto_id")

    gateway = GatewayPagamento()

    try:
        resultado = finalizar_compra(produto_id, gateway)

        return jsonify({
            "mensagem": resultado
        }), 200

    except Exception as e:
        return jsonify({
            "erro": str(e)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)