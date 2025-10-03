# Chopper Platform - Modelo de Administrador
# ==========================================

from app import db
from datetime import datetime
import hashlib

class Admin(db.Model):
    """Modelo para gestionar administradores de la plataforma"""
    
    __tablename__ = 'admins'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='admin')  # admin, chopper
    
    # Campos de control
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    def __init__(self, username, email, password, full_name, role='admin', is_active=True):
        self.username = username
        self.email = email
        self.set_password(password)
        self.full_name = full_name
        self.role = role
        self.is_active = is_active

    def set_password(self, password):
        """Hashea la contraseña para almacenarla de forma segura."""
        self.password_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()

    def check_password(self, password):
        """Verifica si la contraseña proporcionada coincide con el hash almacenado."""
        return self.password_hash == hashlib.sha256(password.encode('utf-8')).hexdigest()

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None
        }

    def __repr__(self):
        return f'<Admin {self.username}>'







