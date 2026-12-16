from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

registros = []

HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Plus - Registro de Horas</title>
<style>
body{font-family:Arial;background:#f3e8ff;margin:0}
header{background:#6d28d9;color:white;padding:20px;text-align:center}
main{max-width:500px;margin:20px auto;background:white;padding:20px;border-radius:10px}
label{display:block;margin:10px 0}input{width:100%;padding:10px;margin-top:5px}
button{background:#6d28d9;color:white;border:0;padding:12px;width:100%;border-radius:5px;margin-top:10px}
.msg{color:green;text-align:center;margin-top:10px}
.item{border-bottom:1px solid #eee;padding:10px 0}
.total{font-weight:bold;margin-top:15px;text-align:center}
</style>
</head>
<body>
<header><h1>PLUS</h1><p>Registro de horas extras - Projetos de Engenharia</p></header>
<main>
<form method="post">
<label>Data<input type="date" name="data" required></label>
<label>Horas extras<input type="number" name="horas" step="0.5" min="0" required></label>
<label>Observacao<input type="text" name="obs" placeholder="Ex.: plantao extra"></label>
<button type="submit">Salvar</button>
</form>
<div class="msg">{{ msg }}</div>
<h3>Horas salvas:</h3>
{% for r in registros %}
<div class="item">{{ r.data }} - {{ r.horas }}h - {{ r.obs }}</div>
{% endfor %}
<div class="total">Total: {{ total }}h</div>
</main>
</body>
</html>"""

@app.route("/", methods=["GET", "POST"])
def index():
    msg = ""
    if request.method == "POST":
        data = request.form.get("data")
        horas = request.form.get("horas")
        obs = request.form.get("obs")
        registros.append({"data": data, "horas": horas, "obs": obs})
        msg = "Salvo com sucesso!"
    total = sum(float(r["horas"]) for r in registros if r["horas"])
    return render_template_string(HTML, msg=msg, registros=registros, total=total)

port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
