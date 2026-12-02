from flask import Flask, request, redirect, render_template_string, send_from_directory
import json, os, time

app = Flask(__name__)
SENHA = "1234"
ARQUIVO = "produtos.json"
PASTA = "static/uploads"
os.makedirs(PASTA, exist_ok=True)

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO) as f:
            return json.load(f)
    return [{"nome":"Parafusadeira Nakasaki 25V","preco":"R$ 149,90","link":"https://s.shopee.com.br/80EhFC4rhr","fotos":[],"desc":"Com maleta + kit completo"}]

def salvar(p):
    with open(ARQUIVO, "w") as f:
        json.dump(p, f)

LOJA = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family:Arial;background:#f5f5f5;margin:0;padding:15px;font-size:18px}
.container{max-width:600px;margin:0 auto;text-align:center}
h1{text-align:center;color:#ee4d2d;font-size:32px}
.card{background:white;border-radius:15px;padding:20px;margin-bottom:25px;box-shadow:0 2px 10px #0001;text-align:center}
.carrossel{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;border-radius:15px}
.carrossel img{width:100%;flex-shrink:0;scroll-snap-align:center;border-radius:15px;max-height:380px;object-fit:cover}
.botao{background:#ee4d2d;color:white;padding:16px;display:block;text-align:center;border-radius:10px;text-decoration:none;font-weight:bold;font-size:20px}
.wpp{position:fixed;bottom:20px;right:20px;background:#25D366;color:white;padding:16px 22px;border-radius:50px;font-weight:bold;text-decoration:none;box-shadow:0 4px 15px #0005;z-index:999;font-size:18px}
h2{font-size:24px}
p{font-size:18px}
</style></head><body>
<div class="container">
<h1>🔥 ACHADINHOS TOP 🔥</h1>
<p>Os melhores achados da Shopee</p>
{% for p in produtos %}
<div class="card">
<div class="carrossel">
{% for foto in p['fotos'] %}<img src="{{foto}}">{% endfor %}
</div>
<p style="font-size:14px;color:#888">👈 Arraste pro lado 👉</p>
<h2>{{p['nome']}}</h2><p>{{p['desc']}}</p>
<h2 style="color:#ee4d2d;font-size:28px">{{p['preco']}}</h2>
<a class="botao" href="{{p['link']}}">🛒 Ver Oferta</a>
</div>
{% endfor %}
</div>
<a class="wpp" href="https://wa.me/5563999581231?text=Oi!%20Vim%20pela%20loja">💬 WhatsApp</a>
</body></html>
"""

ADMIN = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family:Arial;background:#f5f5f5;margin:0;padding:15px;font-size:18px}
.container{max-width:550px;margin:0 auto;text-align:center;background:white;padding:25px;border-radius:15px;box-shadow:0 2px 15px #0001}
input{width:100%;padding:14px;font-size:18px;margin-top:5px;margin-bottom:15px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box}
button{background:#25D366;color:white;padding:16px;width:100%;font-size:20px;border:none;border-radius:10px;font-weight:bold}
a{font-size:18px}
.lista{background:white;max-width:550px;margin:20px auto;padding:20px;border-radius:15px;text-align:center}
</style></head><body>
<div class="container">
<h2>Painel Achadinhos Top</h2>
<form method="post" action="/admin/salvar?senha={{senha}}" enctype="multipart/form-data">
Nome: <br><input name="nome" required><br>
Preço: <br><input name="preco" placeholder="R$ 99,90" required><br>
Descrição: <br><input name="desc"><br>
Link Shopee: <br><input name="link" required><br>
<b>📸 Escolha as fotos:</b><br><br>
Foto 1: <input type="file" name="f1" accept="image/*" required><br>
Foto 2: <input type="file" name="f2" accept="image/*"><br>
Foto 3: <input type="file" name="f3" accept="image/*"><br>
<button>SALVAR PRODUTO</button>
</form>
</div>
<div class="lista">
<h3>Produtos cadastrados:</h3>
{% for i,p in enumerate(produtos) %}
<div style="padding:12px;border-bottom:1px solid #eee">
<b>{{p['nome']}}</b><br>
<a href="/admin/editar/{{i}}?senha={{senha}}">✏️ Editar</a> | <a href="/admin/excluir/{{i}}?senha={{senha}}">Excluir ❌</a>
</div>
{% endfor %}
<br><a href="/">Ver Loja</a>
</div>
</body></html>
"""

EDITAR = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family:Arial;background:#f5f5f5;margin:0;padding:15px;font-size:18px}
.container{max-width:550px;margin:0 auto;text-align:center;background:white;padding:25px;border-radius:15px}
input{width:100%;padding:14px;font-size:18px;margin-top:5px;margin-bottom:15px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box}
button{background:#ee4d2d;color:white;padding:16px;width:100%;font-size:20px;border:none;border-radius:10px;font-weight:bold}
img{width:100px;height:100px;object-fit:cover;border-radius:10px;margin:5px}
</style></head><body>
<div class="container">
<h2>✏️ Editar Produto</h2>
<form method="post" enctype="multipart/form-data">
Nome: <br><input name="nome" value="{{p['nome']}}" required><br>
Preço: <br><input name="preco" value="{{p['preco']}}" required><br>
Descrição: <br><input name="desc" value="{{p['desc']}}"><br>
Link Shopee: <br><input name="