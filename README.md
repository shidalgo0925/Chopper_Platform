# Chopper Platform

## 🚁 Descripción
Plataforma web para conectar choppers en Estados Unidos con clientes en Panamá. Permite gestionar productos, calcular precios con markup automático, y facilitar pedidos a través de códigos QR.

## 🚀 Características Principales

### 🛍️ Panel Público
- Catálogo de productos disponibles
- Detalle de productos con precios
- Formulario de pedidos
- Códigos QR para compartir
- Confirmación de pedidos

### 👤 Panel de Administración
- Login de administradores
- Gestión de productos (CRUD)
- Gestión de pedidos
- Agregar/editar productos
- Control de inventario

### 💰 Sistema de Precios
- Cálculo automático de precios para Panamá
- Markup configurable
- Impuestos incluidos
- Precios en USD y PAB

## 🛠️ Tecnologías

- **Backend:** Flask (Python)
- **Base de Datos:** SQLite
- **Frontend:** HTML5, CSS3, JavaScript
- **ORM:** SQLAlchemy
- **Templates:** Jinja2

## 📦 Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/chopper-platform.git
cd chopper-platform
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicación:
```bash
python run.py
```

## 🌐 URLs

- **Página principal:** http://localhost:5004/
- **Panel admin:** http://localhost:5004/admin/
- **Login admin:** http://localhost:5004/admin/login

## 🔐 Acceso Administrativo

- **Usuario:** admin
- **Contraseña:** admin123
- **Email:** admin@chopper.com

## 📊 Productos de Ejemplo

- iPhone 15 Pro Max ($1,199 USD)
- Nike Air Jordan 1 ($170 USD)
- MacBook Pro 14" ($1,999 USD)
- Coach Handbag ($295 USD)
- Samsung Galaxy S24 Ultra ($1,299.99 USD)

## 🔧 Configuración

### Variables de Entorno
- `SECRET_KEY`: Clave secreta de Flask
- `DEBUG`: Modo debug (True/False)
- `HOST`: Host del servidor (0.0.0.0)
- `PORT`: Puerto del servidor (5004)

### Base de Datos
- SQLite (chopper_platform.db)
- Se crea automáticamente al ejecutar

## 📊 Estado del Proyecto

- ✅ Panel público completo
- ✅ Panel de administración
- ✅ Sistema de productos
- ✅ Sistema de pedidos
- ✅ Códigos QR
- ✅ Cálculo de precios

## 🤝 Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👥 Equipo

- **Desarrollador:** Shidalgo ETS
- **Email:** shidalgo0925@gmail.com

## 📞 Soporte

Para soporte técnico, contactar a: shidalgo0925@gmail.com
