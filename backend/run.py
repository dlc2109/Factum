from app import create_app


# Construye la aplicación usando la configuración central de app.
app = create_app()

# Inicia el servidor solo cuando este archivo se ejecuta directamente.
if __name__ == "__main__":
    app.run(debug=True)
