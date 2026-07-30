from ..models.user import User


# Devuelve el administrador cuando las credenciales son válidas.
def authenticate_user(user_name, password):
    # Evita usar strip o consultar la base con tipos incorrectos.
    if not isinstance(user_name, str) or not isinstance(password, str):
        return None

    # Elimina espacios exteriores del nombre antes de buscarlo.
    user_name = user_name.strip().lower()

    # Rechaza campos vacíos sin consultar la base de datos.
    if not user_name or not password.strip():
        return None

    # Busca el administrador por su nombre de usuario.
    user = User.query.filter_by(user_name=user_name).first()

    # Rechaza la autenticación si el usuario no existe.
    if not user:
        return None

    # Rechaza al administrador si fue marcado como inactivo.
    if not user.active:
        return None

    # Compara la contraseña recibida con el hash almacenado.
    if not user.check_password(password):
        return None

    # Devuelve el modelo únicamente si todas las comprobaciones pasan.
    return user
