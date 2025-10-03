# Chopper Platform - Modelos de Base de Datos
# ============================================

from app import db

# Importar todos los modelos
from .product import Product
from .order import Order
from .admin import Admin

# Exportar todos los modelos para fácil importación
__all__ = ['Product', 'Order', 'Admin', 'db']







