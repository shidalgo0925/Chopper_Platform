#!/usr/bin/env python3
"""
Chopper Platform - Aplicación Principal
=======================================

Plataforma para conectar choppers en Estados Unidos con clientes en Panamá.
"""

from app import create_app, db
from app.models import Product, Order, Admin
import os

def init_database():
    """Inicializar base de datos con datos de ejemplo"""
    print("🚁 Inicializando Chopper Platform...")
    
    # Crear admin por defecto
    admin = Admin.query.filter_by(username='admin').first()
    if not admin:
        admin = Admin(
            username='admin',
            email='admin@chopper.com',
            password='admin123',
            full_name='Administrador Chopper',
            role='admin'
        )
        db.session.add(admin)
        print("   ✅ Administrador creado: admin / admin123")
    
    # Crear productos de ejemplo
    sample_products = [
        {
            'name': 'iPhone 15 Pro Max',
            'description': 'iPhone 15 Pro Max 256GB en color Natural Titanium, completamente nuevo en caja sellada.',
            'price_usd': 1199.00,
            'category': 'Electrónicos',
            'store_name': 'Apple Store',
            'store_location': 'Miami, FL',
            'main_image': 'iphone15.jpg'
        },
        {
            'name': 'Nike Air Jordan 1',
            'description': 'Zapatillas Nike Air Jordan 1 Retro High OG en color Bred, talla 9.5 US.',
            'price_usd': 170.00,
            'category': 'Calzado',
            'store_name': 'Nike Store',
            'store_location': 'Orlando, FL',
            'main_image': 'jordan1.jpg'
        },
        {
            'name': 'MacBook Pro 14"',
            'description': 'MacBook Pro 14 pulgadas con chip M3 Pro, 16GB RAM, 512GB SSD.',
            'price_usd': 1999.00,
            'category': 'Electrónicos',
            'store_name': 'Apple Store',
            'store_location': 'Miami, FL',
            'main_image': 'macbook.jpg'
        },
        {
            'name': 'Coach Handbag',
            'description': 'Bolso Coach de cuero genuino, color negro, perfecto para uso diario.',
            'price_usd': 295.00,
            'category': 'Accesorios',
            'store_name': 'Coach Outlet',
            'store_location': 'Sawgrass Mills, FL',
            'main_image': 'coach_bag.jpg'
        },
        {
            'name': 'Samsung Galaxy S24 Ultra',
            'description': 'Samsung Galaxy S24 Ultra 256GB en color Titanium Black, con S Pen incluido.',
            'price_usd': 1299.99,
            'category': 'Electrónicos',
            'store_name': 'Best Buy',
            'store_location': 'Fort Lauderdale, FL',
            'main_image': 'samsung_s24.jpg'
        }
    ]
    
    for product_data in sample_products:
        existing_product = Product.query.filter_by(name=product_data['name']).first()
        if not existing_product:
            product = Product(**product_data)
            product.calculate_panama_price()  # Calcular precio con markup
            db.session.add(product)
            print(f"   ✅ Producto creado: {product.name} - ${product.price_usd} USD / ${product.price_panama} PAB")
    
    db.session.commit()
    print("   ✅ Base de datos inicializada")

def main():
    """Función principal"""
    app = create_app()
    
    with app.app_context():
        # Inicializar base de datos
        init_database()
        
        print("\n🚁 Chopper Platform iniciada exitosamente!")
        print("=" * 50)
        print("📱 Aplicación configurada:")
        print(f"   🌐 Host: {app.config['HOST']}")
        print(f"   🔌 Puerto: {app.config['PORT']}")
        print(f"   🐛 Debug: {app.config['DEBUG']}")
        print(f"   🔗 URL: http://{app.config['HOST']}:{app.config['PORT']}")
        print("\n✅ Sistema listo para usar!")
        print("   🏠 Página principal: http://localhost:5004/")
        print("   👤 Panel admin: http://localhost:5004/admin/")
        print("   📱 Usuario: admin / Contraseña: admin123")
        print("\n🛑 Presiona Ctrl+C para detener el servidor")
        print("-" * 50)
        
        # Ejecutar aplicación
        app.run(
            host=app.config['HOST'],
            port=app.config['PORT'],
            debug=app.config['DEBUG']
        )

if __name__ == '__main__':
    main()







