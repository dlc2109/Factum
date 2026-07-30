from ..database import database
from werkzeug.security import generate_password_hash, check_password_hash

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

    # Valida, protege y guarda la contraseña recibida.
    def set_password(self, password):
        if not isinstance(password, str):
            raise ValueError("La contraseña debe ser un texto.")

        if not password.strip():
            raise ValueError("La contraseña no puede estar vacía.")

        if len(password) < 8:
            raise ValueError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        if len(password) > 128:
            raise ValueError(
                "La contraseña no puede tener más de 128 caracteres."
            )

        self.password_hash = generate_password_hash(password)

    # Comprueba si la contraseña recibida coincide con el hash guardado.
    def check_password(self, password):
        if not isinstance(password, str):
            return False

        if not password.strip():
            return False

        if not self.password_hash:
            return False

        return check_password_hash(self.password_hash, password)
