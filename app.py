from flask import Flask
app = Flask(__name__)

produtos = [
    {"nome": "Parafusadeira Furadeira 1X Bateria 25V Nakasaki Sem Fio Profissional Kit Completo com Maleta", "preco": "R$ 88,35", "old": "R$ 19,90", "emoji": "💡", "link": "https://s.shopee.com.br/80EhFC4rhr"},
    {"nome": "Farol LED Projetor H4 Moto", "preco": "R$ 59,90", "old": "R$ 129,90", "emoji": "🏍️", "link": "COLOQUE_SEU_LINK_AQUI"},
    {"nome": "Suporte Celular Moto", "preco": "R$ 24,90", "old": "R$ 49,90", "emoji": "📱", "link": "COLOQUE_SEU_LINK_AQUI"},
    {"nome": "Fone Bluetooth Sem Fio", "preco": "R$ 39,90", "old": "R$ 89,90", "emoji": "🎧", "link": "COLOQUE_SEU_LINK_AQUI"},
    {"nome": "Luminária LED USB", "preco": "R$ 19,90", "old": "R$ 39,90", "emoji": "🔦", "link": "COLOQUE_SEU_LINK_AQUI"},
    {"nome": "Kit Ferramentas 108 Peças", "preco": "R$ 89,90", "old": "R$ 179,90", "emoji": "🧰", "link": "COLOQUE_SEU_LINK_AQUI"},
]

@app.route("/")
def home():
    cards = ""
    for p in produtos:
        cards += f"""
        <div style="background:white;border-radius:16px;padding:16px;text-align:center;box-shadow:0 2px 10px #00000010">
            <div style="font-size:50px">{p['emoji']}</div>
            <h3 style="font-size:16px;margin:10px 0">{p['nome']}</h3>
            <p><s style="color:#999">{p['old']}</s> <b style="color:#ee4d2d;font-size:20px">{p['preco']}</b></p>
            <a href="{p['link']}" target="_blank" style="display:block;background:#ee4d2d;color:white;padding:12px;border-radius:10px;text-decoration:none;font-weight:bold">Ver na Shopee 🛒</a>
        </div>
        """
    return f"""
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Achadinhos Top</title></head>
    <body style="font-family:sans-serif;background:#fff5f0;margin:0">
    <div style="background:#ee4d2d;color:white;padding:24px;text-align:center">
        <h1 style="margin:0">🔥 ACHADINHOS TOP 🔥</h1>
        <p>Os produtos mais baratos da Shopee, todo dia!</p>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:12px;max-width:800px;margin:auto">{cards}</div>
    <p style="text-align:center;color:#888;padding:20px">© Achadinhos Top - Links de afiliado</p>
    <a href="https://wa.me/5563999581231?text=Oi!%20Vim%20pela%20loja%20Achadinhos%20Top%20e%20quero%20saber%20mais!" 
   style="position:fixed; bottom:20px; right:20px; background:#25D366; color:white; padding:15px 20px; border-radius:50px; font-weight:bold; text-decoration:none; box-shadow:0 4px 15px rgba(0,0,0,0.3); z-index:999; font-family:Arial;">
   💬 Falar no WhatsApp
</a>
</body></html>
    """

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)