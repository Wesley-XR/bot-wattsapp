from flask import Flask, request, redirect, render_template_string
import json, os

app = Flask(__name__)
SENHA = "1234"
ARQUIVO = "produtos.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO) as f:
            return json.load(f)
    return [
        {"nome":"Parafusadeira Nakasaki 25V","preco":"R$ 149,90","link":"https://s.shopee.com.br/80EhFC4rhr","fotos":["foto1.jpg","foto2.jpg","foto3.jpg"],"desc":"Com maleta + kit completo"}
    ]

def salvar(produtos):
    with open(ARQUIVO, "w") as f:
        json.dump(produtos, f)

LOJA = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family:Arial;background:#f5f5f5;margin:0;padding:15px}
h1{text-align:center;color:#ee4d2d}
.card{background:white;border-radius:15px;padding:15px;margin-bottom:20px;box-shadow:0 2px 10px #0001}
.carrossel{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;border-radius:15px}
.carrossel img{width:100%;flex-shrink:0;scroll-snap-align:center;border-radius:15px}
.botao{background:#ee4d2d;color:white;padding:14px;display:block;text-align:center;border-radius:10px;text-decoration:none;font-weight:bold;font-size:18px}
.wpp{position:fixed;bottom:20px;right:20px;background:#25D366;color:white;padding:15px 20px;border-radius:50px;font-weight:bold;text-decoration:none;box-shadow:0 4px 15px #0005;z-index:999}
</style></head><body>
<h1>🔥 ACHADINHOS TOP 🔥</h1>
<p style="text-align:center">Os melhores achados da Shopee</p>
{% for p in produtos %}
<div class="card">
<div class="carrossel">
{% for foto in p['fotos'] %}<img src="{{foto}}">{% endfor %}
</div>
<p style="text-align:center;font-size:12px;color:#888">👈 Arraste pro lado 👉</p>
<h2>{{p['nome']}}</h2><p>{{p['desc']}}</p>
<h2 style="color:#ee4d2d">{{p['preco']}}</h2>
<a class="botao" href="{{p['link']}}">🛒 Ver Oferta</a>
</div>
{% endfor %}
<a class="wpp" href="https://wa.me/5563999581231?text=Oi!%20Vim%20pela%20loja">💬 WhatsApp</a>
</body></html>
"""

ADMIN = """
<h2>Painel Achadinhos Top</h2>
<form method="post" action="/admin/salvar?senha={{senha}}">
Nome: <br><input name="nome" required style="width:100%;padding:10px"><br><br>
Preço: <br><input name="preco" placeholder="R$ 99,90" required style="width:100%;padding:10px"><br><br>
Descrição: <br><input name="desc" style="width:100%;padding:10px"><br><br>
Link Shopee: <br><input name="link" required style="width:100%;padding:10px"><br><br>
Link Foto 1: <br><input name="f1" required style="width:100%;padding:10px"><br><br>
Link Foto 2: <br><input name="f2" style="width:100%;padding:10px"><br><br>
Link Foto 3: <br><input name="f3" style="width:100%;padding:10px"><br><br>
<button style="background:#25D366;color:white;padding:15px;width:100%;font-size:18px;border:none;border-radius:10px">SALVAR PRODUTO</button>
</form><hr>
<h3>Produtos cadastrados:</h3>
{% for i,p in enumerate(produtos) %}
{{p['nome']}} - <a href="/admin/excluir/{{i}}?senha={{senha}}">Excluir ❌</a><br>
{% endfor %}
<br><a href="/">Ver Loja</a>
"""

@app.route("/")
def loja():
    return render_template_string(LOJA, produtos=carregar())

@app.route("/admin")
def admin():
    senha = request.args.get("senha","")
    if senha != SENHA:
        return '<h2>Digite a senha</h2><form>Senha: <input name="senha" type="password"><button>Entrar</button></form>'
    return render_template_string(ADMIN, produtos=carregar(), senha=senha, enumerate=enumerate)

@app.route("/admin/salvar", methods=["POST"])
def salvar_prod():
    senha = request.args.get("senha","")
    if senha != SENHA: return "Senha errada"
    produtos = carregar()
    fotos = [request.form["f1"]]
    if request.form["f2"]: fotos.append(request.form["f2"])
    if request.form["f3"]: fotos.append(request.form["f3"])
    produtos.append({"nome":request.form["nome"],"preco":request.form["preco"],"desc":request.form["desc"],"link":request.form["link"],"fotos":fotos})
    salvar(produtos)
    return redirect(f"/admin?senha={senha}")

@app.route("/admin/excluir/<int:i>")
def excluir(i):
    senha = request.args.get("senha","")
    if senha != SENHA: return "Senha errada"
    produtos = carregar()
    if 0 <= i < len(produtos):
        produtos.pop(i); salvar(produtos)
    return redirect(f"/admin?senha={senha}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)