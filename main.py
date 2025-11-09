from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Koray Bot Server Çalışıyor 💠"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print("Webhook verisi:", data)
    return {"status": "ok"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
