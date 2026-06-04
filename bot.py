#---Importation des bibliothèques et modules
from fastapi import FastAPI
from pydantic import BaseModel

# Définition de l'application
app = FastAPI() 

# Définition de la structure des données attendues (JSON)
class UserMessage(BaseModel):
    message: str

# --- Création de la route bot
@app.post('/bot')
def bot_response(data: UserMessage):
    # Accès direct à la variable grâce à Pydantic
    message = data.message    
    if "bonjour" in message.lower():
        return {"response": "Bonjour à vous!"}
    elif "au revoir" in message.lower():
        return {"response": "A bientot !"}
    else:
        return {"response": "Je ne comprends pas"}