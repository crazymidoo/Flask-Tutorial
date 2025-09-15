# Importo Flask, redirect per reindirizzare a un'altra pagina e url_for per trovare indirizzo di una funzione
from flask import Flask, redirect, url_for

# Creo una "app" Flask
app = Flask(__name__)

@app.route("/") # Quando qualcuno visita la pagina principale...
def home(): # Esegui questa funzione
    return "Hello! this is the main page <h1>HELLO</h1>" # Che mostra questo testo

@app.route("/<name>") # Crea una pagina web che cambia in base a quello che scrivi nell'indirizzo
def user(name): # name prende il valore scritto nell'URL, quindi se vado su /Ahmed, name = "Ahmed"
    return f"Hello {name}!" # Se name=Ahmed, Hello Ahmed

@app.route("/admin") # Quando qualcuno visita la pagina (admin)...
def admin(): #Esegui questa funzione
    return redirect(url_for("user", name="Admin!")) # Prendi l'indirizzo della funzione home(), quindi / 

if __name__ == "__main__":
    app.run()