from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 API rodando com sucesso!"

@app.route('/cortar-video', methods=['POST'])
def cortar_video():
    data = request.get_json()
    link = data.get('link')

    if not link:
        return jsonify({"erro": "Nenhum link foi fornecido"}), 400

    return jsonify({"mensagem": f"Cortes gerados com sucesso para o link: {link}"}), 200

if __name__ == '__main__':
    app.run(debug=True)