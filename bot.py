#---Importation des bibliothèques et modules
from flask import Flask, request, jsonify

#Définition de l'application
app = Flask(__name__)

#---Création de la route bot permettant au bot de répondre à une question dès que l'utilisateur envoie une requete
@app.route('/bot', methods=['POST'])
def bot_response():
    data = request.get_json()
    message = data.get("message", "")
    if "bonjour" in message.lower():
        return jsonify({"response": "Bonjour à vous!"})
    elif "au revoir" in message.lower():
        return jsonify({"response": "A bientot !"})
    else:
        return jsonify({"response": "Je ne comprends pas"})

#---Exécution de l'application   
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
