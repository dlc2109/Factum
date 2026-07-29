from flask import Flask
from .database import database
from .models.user import User


# Esta función construye y configura la aplicación Flask.
def create_app():
    # Crea la instancia principal de Flask.
    app = Flask(__name__)

    # Indica que SQLite guardará los datos en instance/factum.db.
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///factum.db"

    # Conecta la instancia compartida de SQLAlchemy con Flask.
    database.init_app(app)

    # Activa el contexto necesario para trabajar con la base de datos.
    with app.app_context():
        # Crea solamente las tablas que todavía no existen.
        database.create_all()

    # Entrega la aplicación configurada al archivo que la ejecutará.
    return app



# create_app() crea, configura y devuelve la aplicación Flask.
# SQLALCHEMY_DATABASE_URI es una clave que Flask-SQLAlchemy reconoce para encontrar la base de datos.
# init_app(app) conecta SQLAlchemy antes de intentar utilizarlo para crear tablas.
# # app.app_context() activa el contexto necesario para que SQLAlchemy use la configuración de esa aplicación.