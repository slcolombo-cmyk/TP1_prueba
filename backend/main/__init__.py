import flask import Flask
from dotenv import load_dotenv

# Inicializar la aplicacion Flask
def create_app():
    app = Flask(__name__)
    load_dotenv()
    return app

