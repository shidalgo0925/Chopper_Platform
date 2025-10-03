import os

class Config:
    # Configuración básica de Flask
    SECRET_KEY = os.environ.get("SECRET_KEY", "chopper_platform_secret_key_2024")
    DEBUG = os.environ.get("DEBUG", True)
    FLASK_ENV = os.environ.get("FLASK_ENV", "development")

    # Base de datos
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///chopper_platform.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Configuración de archivos
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER", "uploads")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

    # Configuración de la aplicación
    APP_NAME = os.environ.get("APP_NAME", "Chopper Platform")
    APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
    COMPANY_NAME = os.environ.get("COMPANY_NAME", "Chopper Services")
    
    # Configuración de servidor
    HOST = os.environ.get("HOST", "0.0.0.0")
    PORT = int(os.environ.get("PORT", 5004))







