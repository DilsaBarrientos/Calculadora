from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/operar")
def operar():
    try:
        x = float(request.args.get("x", 0))
        y = float(request.args.get("y", 0))
        operacion = request.args.get("op", "suma")

        if operacion == "suma":
            resultado = x + y
        elif operacion == "resta":
            resultado = x - y
        elif operacion == "mul":
            resultado = x * y
        elif operacion == "div":
            if y == 0:
                return jsonify(error="No se puede dividir entre 0"), 400
            resultado = x / y
        else:
            return jsonify(error="Operación no válida"), 400

        return jsonify(resultado=resultado)

    except Exception as e:
        return jsonify(error=str(e)), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)

