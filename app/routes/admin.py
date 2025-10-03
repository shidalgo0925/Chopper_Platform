# Chopper Platform - Rutas de Administración
# ==========================================

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash, current_app, session
from app.models import Product, Order, Admin, db
from werkzeug.utils import secure_filename
import os
import uuid
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

def login_required(f):
    """Decorator para requerir login"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login para administradores"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        admin = Admin.query.filter_by(username=username, is_active=True).first()
        
        if admin and admin.check_password(password):
            session['admin_id'] = admin.id
            session['admin_username'] = admin.username
            session['admin_role'] = admin.role
            
            # Actualizar último login
            admin.last_login = datetime.utcnow()
            db.session.commit()
            
            flash('¡Bienvenido!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
    
    return render_template('admin/login.html')

@admin_bp.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('admin.login'))

@admin_bp.route('/')
@login_required
def dashboard():
    """Dashboard de administración"""
    try:
        # Estadísticas
        total_products = Product.query.count()
        available_products = Product.query.filter_by(status='available').count()
        total_orders = Order.query.count()
        pending_orders = Order.query.filter_by(status='pending').count()
        
        # Productos recientes
        recent_products = Product.query.order_by(Product.created_at.desc()).limit(5).all()
        
        # Pedidos recientes
        recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()
        
        return render_template('admin/dashboard.html',
                             total_products=total_products,
                             available_products=available_products,
                             total_orders=total_orders,
                             pending_orders=pending_orders,
                             recent_products=recent_products,
                             recent_orders=recent_orders)
    
    except Exception as e:
        flash(f'Error al cargar el dashboard: {str(e)}', 'error')
        return render_template('admin/dashboard.html')

@admin_bp.route('/products')
@login_required
def products():
    """Gestión de productos"""
    try:
        products = Product.query.order_by(Product.created_at.desc()).all()
        return render_template('admin/products.html', products=products)
    except Exception as e:
        flash(f'Error al cargar productos: {str(e)}', 'error')
        return render_template('admin/products.html', products=[])

@admin_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
def add_product():
    """Agregar nuevo producto"""
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            name = request.form.get('name', '').strip()
            description = request.form.get('description', '').strip()
            price_usd = float(request.form.get('price_usd', 0))
            category = request.form.get('category', '').strip()
            store_name = request.form.get('store_name', '').strip()
            store_location = request.form.get('store_location', '').strip()
            
            # Validaciones
            if not name or not price_usd:
                flash('Nombre y precio son requeridos', 'error')
                return render_template('admin/add_product.html')
            
            # Procesar imagen principal
            if 'main_image' not in request.files:
                flash('Imagen principal es requerida', 'error')
                return render_template('admin/add_product.html')
            
            main_image_file = request.files['main_image']
            if main_image_file.filename == '':
                flash('Imagen principal es requerida', 'error')
                return render_template('admin/add_product.html')
            
            if main_image_file and allowed_file(main_image_file.filename):
                filename = secure_filename(main_image_file.filename)
                # Agregar timestamp para evitar conflictos
                filename = f"{uuid.uuid4().hex}_{filename}"
                main_image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                main_image_file.save(main_image_path)
            else:
                flash('Formato de imagen no válido', 'error')
                return render_template('admin/add_product.html')
            
            # Crear producto
            product = Product(
                name=name,
                description=description,
                price_usd=price_usd,
                category=category,
                store_name=store_name,
                store_location=store_location,
                main_image=filename
            )
            
            # Calcular precio en Panamá
            product.calculate_panama_price()
            
            db.session.add(product)
            db.session.commit()
            
            flash(f'Producto "{product.name}" agregado exitosamente', 'success')
            return redirect(url_for('admin.products'))
        
        except Exception as e:
            flash(f'Error al agregar producto: {str(e)}', 'error')
            return render_template('admin/add_product.html')
    
    return render_template('admin/add_product.html')

@admin_bp.route('/products/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
def edit_product(product_id):
    """Editar producto"""
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        try:
            # Actualizar datos
            product.name = request.form.get('name', '').strip()
            product.description = request.form.get('description', '').strip()
            product.price_usd = float(request.form.get('price_usd', 0))
            product.category = request.form.get('category', '').strip()
            product.store_name = request.form.get('store_name', '').strip()
            product.store_location = request.form.get('store_location', '').strip()
            product.status = request.form.get('status', 'available')
            
            # Recalcular precio en Panamá
            product.calculate_panama_price()
            
            # Procesar nueva imagen si se sube
            if 'main_image' in request.files:
                main_image_file = request.files['main_image']
                if main_image_file.filename != '' and allowed_file(main_image_file.filename):
                    filename = secure_filename(main_image_file.filename)
                    filename = f"{uuid.uuid4().hex}_{filename}"
                    main_image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                    main_image_file.save(main_image_path)
                    product.main_image = filename
            
            db.session.commit()
            flash(f'Producto "{product.name}" actualizado exitosamente', 'success')
            return redirect(url_for('admin.products'))
        
        except Exception as e:
            flash(f'Error al actualizar producto: {str(e)}', 'error')
    
    return render_template('admin/edit_product.html', product=product)

@admin_bp.route('/orders')
@login_required
def orders():
    """Gestión de pedidos"""
    try:
        orders = Order.query.order_by(Order.created_at.desc()).all()
        return render_template('admin/orders.html', orders=orders)
    except Exception as e:
        flash(f'Error al cargar pedidos: {str(e)}', 'error')
        return render_template('admin/orders.html', orders=[])

@admin_bp.route('/orders/<int:order_id>/update_status', methods=['POST'])
@login_required
def update_order_status(order_id):
    """Actualizar estado de pedido"""
    try:
        order = Order.query.get_or_404(order_id)
        new_status = request.form.get('status', '').strip()
        
        if new_status in ['pending', 'confirmed', 'processing', 'shipped', 'delivered', 'cancelled']:
            order.status = new_status
            db.session.commit()
            flash(f'Estado del pedido {order.order_number} actualizado a {new_status}', 'success')
        else:
            flash('Estado no válido', 'error')
    
    except Exception as e:
        flash(f'Error al actualizar estado: {str(e)}', 'error')
    
    return redirect(url_for('admin.orders'))

def allowed_file(filename):
    """Verificar si el archivo tiene una extensión permitida"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']







