from flask import Flask, render_template_string, jsonify, request
import datetime

app = Flask(__name__)

# Data Simpanan Sementara (Database internal)
store_data = {
    "product_name": "Sepatu Roda Flash Sale Gen-Z",
    "price": "Rp 15.000",
    "stock": 1,
    "orders": []
}

@app.route('/')
def home():
    # Halaman Toko yang dibuka di Browser HP
    html_page = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mini E-Commerce Sandbox</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; background-color: #f4f6f9; color: #333; }
            .card { background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); max-width: 400px; margin: auto; }
            .btn { display: block; width: 100%; background: #e23e57; color: white; text-align: center; padding: 12px; border: none; border-radius: 5px; font-size: 16px; font-weight: bold; cursor: pointer; text-decoration: none; }
            .btn:disabled { background: #bdc3c7; cursor: not-allowed; }
            .badge { background: #ffebee; color: #c62828; padding: 5px 10px; border-radius: 5px; font-weight: bold; display: inline-block; margin-bottom: 15px; }
            .success-badge { background: #e8f5e9; color: #2e7d32; padding: 3px 8px; border-radius: 5px; font-weight: bold; font-size: 12px; }
            .order-box { background: #fff; padding: 15px; border-radius: 8px; max-width: 400px; margin: 20px auto; border-left: 5px solid #2e7d32; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="badge">⚡ FLASH SALE LIVE</div>
            <h2>{{ data.product_name }}</h2>
            <p style="font-size: 24px; color: #e23e57; font-weight: bold; margin: 5px 0;">{{ data.price }}</p>
            <p>Stok Tersedia: <strong style="color: {% if data.stock > 0 %}#2e7d32{% else %}#c62828{% endif %}; font-size: 18px;">{{ data.stock }}</strong></p>
            
            {% if data.stock > 0 %}
                <button class="btn" onclick="beliManual()">Beli Sekarang (Manual)</button>
            {% else %}
                <button class="btn" disabled>Yahh, Habis!</button>
            {% endif %}
        </div>

        <div style="max-width: 400px; margin: 20px auto; text-align: center;">
            <button onclick="window.location.reload()" style="background: #3498db; color: white; border: none; padding: 8px 15px; border-radius: 4px; cursor: pointer;">🔄 Refresh Toko</button>
            <button onclick="resetStok()" style="background: #7f8c8d; color: white; border: none; padding: 8px 15px; border-radius: 4px; cursor: pointer; margin-left: 10px;">♻️ Reset Stok</button>
        </div>

        {% if data.orders %}
        <div class="order-box">
            <h3>🎉 Log Pesanan Masuk:</h3>
            <ul style="padding-left: 20px;">
                {% for order in data.orders %}
                    <li style="margin-bottom: 8px;"><strong>{{ order.buyer }}</strong> mengamankan barang via <span class="success-badge">{{ order.via }}</span> pada jam <code>{{ order.time }}</code></li>
                {% endfor %}
            </ul>
        </div>
        {% endif %}

        <script>
            function beliManual() {
                fetch('/checkout', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ buyer: 'User_Manual_HP' })
                })
                .then(res => res.json())
                .then(data => {
                    alert(data.message);
                    window.location.reload();
                });
            }
            function resetStok() {
                fetch('/reset').then(() => window.location.reload());
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html_page, data=store_data)

@app.route('/checkout', methods=['POST'])
def checkout():
    # API Endpoint yang bakal ditembak kilat oleh Bot kamu
    req_data = request.get_json() or {}
    buyer_name = req_data.get("buyer", "Unknown Bot")
    via_method = "BOT_TERMUX" if "AL_Bot" in buyer_name else "MANUAL_BROWSER"

    if store_data["stock"] > 0:
        store_data["stock"] -= 1
        waktu_sekarang = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        store_data["orders"].append({
            "buyer": buyer_name,
            "via": via_method,
            "time": waktu_sekarang
        })
        return jsonify({"status": "success", "message": f"Sukses direbut oleh {buyer_name}!"}), 200
    else:
        return jsonify({"status": "failed", "message": "Gagal! Stok habis keduluan pembeli lain."}), 400

@app.route('/reset')
def reset():
    store_data["stock"] = 10
    store_data["orders"] = []
    return jsonify({"status": "reset done"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
