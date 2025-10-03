# Chopper Platform - Modelo de Producto
# =====================================

from app import db
from datetime import datetime
import uuid

class Product(db.Model):
    """Modelo para gestionar productos de la chopper"""
    
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    product_code = db.Column(db.String(20), unique=True, nullable=False)
    
    # Información del producto
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price_usd = db.Column(db.Float, nullable=False)
    price_panama = db.Column(db.Float, nullable=True)  # Precio en Panamá con ganancia
    
    # Imágenes
    main_image = db.Column(db.String(200), nullable=False)
    additional_images = db.Column(db.Text, nullable=True)  # JSON string con URLs de imágenes adicionales
    
    # Categoría y estado
    category = db.Column(db.String(50), nullable=True)
    status = db.Column(db.String(20), default='available')  # available, sold, unavailable
    
    # Información de la tienda
    store_name = db.Column(db.String(100), nullable=True)
    store_location = db.Column(db.String(200), nullable=True)
    
    # Fechas
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    orders = db.relationship('Order', backref='product', lazy=True)
    
    def __init__(self, **kwargs):
        super(Product, self).__init__(**kwargs)
        if not self.product_code:
            self.product_code = self.generate_product_code()
    
    def generate_product_code(self):
        """Generar código único de producto"""
        timestamp = datetime.now().strftime("%Y%m%d")
        unique_id = str(uuid.uuid4())[:8].upper()
        return f"CH-{timestamp}-{unique_id}"
    
    def __repr__(self):
        return f'<Product {self.product_code}>'
    
    def to_dict(self):
        """Convertir a diccionario para JSON"""
        return {
            'id': self.id,
            'product_code': self.product_code,
            'name': self.name,
            'description': self.description,
            'price_usd': self.price_usd,
            'price_panama': self.price_panama,
            'main_image': self.main_image,
            'additional_images': self.additional_images,
            'category': self.category,
            'status': self.status,
            'store_name': self.store_name,
            'store_location': self.store_location,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def is_available(self):
        """Verificar si el producto está disponible"""
        return self.status == 'available'
    
    def calculate_panama_price(self, markup_percentage=30):
        """Calcular precio en Panamá con markup"""
        if self.price_usd:
            self.price_panama = round(self.price_usd * (1 + markup_percentage / 100), 2)
        return self.price_panama







