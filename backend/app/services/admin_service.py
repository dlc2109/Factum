from sqlalchemy.exc import SQLAlchemyError

from ..database import database
from ..models.user import User


# Crea el único usuario administrador permitido en el MVP.
def create_admin_user(user_name, password):
    if not isinstance(user_name, str):
        raise ValueError("El nombre de usuario debe ser un texto.")

    user_name = user_name.strip().lower()

    if not user_name:
        raise ValueError("El nombre de usuario no puede estar vacío.")

    if len(user_name) < 3:
        raise ValueError(
            "El nombre de usuario debe tener al menos 3 caracteres."
        )

    if len(user_name) > 80:
        raise ValueError(
            "El nombre de usuario no puede tener más de 80 caracteres."
        )

    existing_admin = User.query.first()

    if existing_admin:
        raise ValueError(
            "Ya existe un usuario administrador. No se puede crear otro."
        )

    admin_user = User(user_name=user_name)
    admin_user.set_password(password)

    try:
        database.session.add(admin_user)
        database.session.commit()
    except SQLAlchemyError:
        database.session.rollback()
        raise

    return admin_user
