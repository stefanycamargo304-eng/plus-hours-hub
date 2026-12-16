from flask import Flask, request, render_template_string
app = Flask(__name__)
HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Plus - Registro de Horas</title>
<style>
body{font-family:Arial;background:#f3e8ff;margin:0}
header{background:#6d28d9;color:white;padding:20px;text-align:center}
main{max-width:500px;margin:20px auto;background:white;padding:20px;border-radius:12px}
label{display:block;margin:10px 0}input{width:100%;padding:10px;margin-top:5px}
button{background:#6d28d9;color:white;border:0;padding:12px;width:100%;border-radius:8px}
.msg{color:green;text-align:center;margin-top:10px}
</style>
</head>
<body>
<><h1>PLUS</h1><p>Registro de horas extras - Projetos de Engenharia</p></header>
<main>
<form method="post">
<label>Data<input type="date" name="data" required></label>
<label>Horas extras<input type="number" name="horas" step="0.5" min="0" required></label>
<label>Observacao<input type="text" name="obs" placeholder="Ex.: plantao extra"></label>
<button type="submit">Salvar</button>
</form>
<div class="msg">{{ msg }}</div>
</main>
</body>
</html>"""
@app.route("/", methods=["GET", "POST"])
def index(): return render_template_string(HTML, msg="")
import os; port = int(os.environ.get("PORT", 5000)); app.run(host="0.0.0.0", port=port)
