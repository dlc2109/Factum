from ..database import database

# Representa al usuario administrador que puede acceder a Factum.
class User(database.Model):
    __tablename__ = "users"

    # Identificador único generado al guardar el usuario.
    id = database.Column(
        database.Integer,
        primary_key=True
    )

    # Nombre utilizado para iniciar sesión.
    user_name = database.Column(
        database.String(80),
        unique=True,
        nullable=False
    )

    # Guarda la contraseña protegida, nunca la contraseña original.
    password_hash = database.Column(
        database.String(255),
        nullable=False
    )

    # Permite impedir el acceso sin eliminar al usuario.
    active = database.Column(
        database.Boolean,
        nullable=False,
        default=True
    )