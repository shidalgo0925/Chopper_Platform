# Chopper Platform - Rutas Públicas
# =================================

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash, current_app
from app.models import Product, Order, db
from werkzeug.utils import secure_filename
import os
# QR code functionality will be simplified

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    """Página principal - Galería de productos"""
    try:
        # Obtener productos disponibles
        products = Product.query.filter_by(status='available').order_by(Product.created_at.desc()).all()
        
        # Agrupar por categoría
        categories = {}
        for product in products:
            category = product.category or 'Sin categoría'
            if category not in categories:
                categories[category] = []
            categories[category].append(product)
        
        return render_template('public/index.html', categories=categories, products=products)
    except Exception as e:
        return render_template('public/index.html', categories={}, products=[], error=str(e))

@public_bp.route('/product/<int:product_id>')
def product_detail(product_id):
    """Página de detalle del producto"""
    try:
        product = Product.query.get_or_404(product_id)
        return render_template('public/product_detail.html', product=product)
    except Exception as e:
        flash('Error al cargar el producto', 'error')
        return redirect(url_for('public.index'))

@public_bp.route('/order/<int:product_id>', methods=['GET', 'POST'])
def create_order(product_id):
    """Crear pedido para un producto"""
    try:
        product = Product.query.get_or_404(product_id)
        
        if request.method == 'POST':
            # Procesar formulario de pedido
            customer_name = request.form.get('customer_name', '').strip()
            customer_email = request.form.get('customer_email', '').strip()
            customer_phone = request.form.get('customer_phone', '').strip()
            customer_whatsapp = request.form.get('customer_whatsapp', '').strip()
            quantity = int(request.form.get('quantity', 1))
            notes = request.form.get('notes', '').strip()
            
            # Validaciones básicas
            if not customer_name:
                flash('El nombre es requerido', 'error')
                return render_template('public/order_form.html', product=product)
            
            if not customer_phone and not customer_whatsapp:
                flash('Debe proporcionar al menos un número de teléfono o WhatsApp', 'error')
                return render_template('public/order_form.html', product=product)
            
            # Calcular precio total
            total_price = product.price_panama * quantity if product.price_panama else product.price_usd * quantity
            
            # Crear pedido
            order = Order(
                customer_name=customer_name,
                customer_email=customer_email,
                customer_phone=customer_phone,
                customer_whatsapp=customer_whatsapp,
                product_id=product.id,
                quantity=quantity,
                total_price=total_price,
                notes=notes
            )
            
            db.session.add(order)
            db.session.commit()
            
            flash(f'¡Pedido creado exitosamente! Número de pedido: {order.order_number}', 'success')
            return redirect(url_for('public.order_success', order_id=order.id))
        
        return render_template('public/order_form.html', product=product)
    
    except Exception as e:
        flash('Error al procesar el pedido', 'error')
        return redirect(url_for('public.index'))

@public_bp.route('/order/success/<int:order_id>')
def order_success(order_id):
    """Página de confirmación de pedido"""
    try:
        order = Order.query.get_or_404(order_id)
        return render_template('public/order_success.html', order=order)
    except Exception as e:
        flash('Error al cargar la confirmación del pedido', 'error')
        return redirect(url_for('public.index'))

@public_bp.route('/api/products')
def api_products():
    """API para obtener productos"""
    try:
        products = Product.query.filter_by(status='available').all()
        return jsonify([product.to_dict() for product in products])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@public_bp.route('/api/product/<int:product_id>')
def api_product_detail(product_id):
    """API para obtener detalle de un producto"""
    try:
        product = Product.query.get_or_404(product_id)
        return jsonify(product.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@public_bp.route('/qr/<int:product_id>')
def generate_qr(product_id):
    """Generar código QR para un producto (versión simplificada)"""
    try:
        product = Product.query.get_or_404(product_id)
        
        # URL del producto
        product_url = request.url_root + url_for('public.product_detail', product_id=product.id)
        
        # Por ahora, solo mostrar el enlace (QR se implementará después)
        return render_template('public/qr_code.html', 
                             product=product, 
                             product_url=product_url)
    
    except Exception as e:
        flash('Error al generar el código QR', 'error')
        return redirect(url_for('public.index'))

@public_bp.route('/share/<int:product_id>')
def share_product(product_id):
    """Página para compartir producto con enlaces y QR"""
    try:
        product = Product.query.get_or_404(product_id)
        product_url = request.url_root + url_for('public.product_detail', product_id=product.id)
        
        return render_template('public/share_product.html', 
                             product=product, 
                             product_url=product_url)
    
    except Exception as e:
        flash('Error al cargar la página de compartir', 'error')
        return redirect(url_for('public.index'))
