from flask import Flask, render_template, request
import json
app = Flask(__name__)

falas = []



@app.route("/", methods=["GET", "POST"])
def home():
    nome = None
    if request.method == "POST":
        nome = request.form["nome"]
        falas.append(nome)
    with open("falas.json", "w", encoding="utf-8") as f:
        json.dump({"falas:": falas}, f )
    return render_template("index.html", nome=falas)




app.run(host="0.0.0.0", port=5000, debug=True)
