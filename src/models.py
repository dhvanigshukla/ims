import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Categories Table
class Category(db.Model):
    __tablename__ = 'categories'

    category_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    category_name = db.Column(db.String, unique=True, nullable=False)
    description = db.Column(db.Text)

    products = db.relationship('Product', backref='category', cascade="all, delete")

    # Constructor Method
    def __init__(self, category_name: str, description: str = None):
        self.category_name = category_name
        self.description = description

    # Serialize Method
    def serialize(self):
        return {
            'category_id': self.category_id,
            'category_name': self.category_name,
            'description': self.description
        }

# Suppliers table
class Supplier(db.Model):
    __tablename__ = 'suppliers'
    supplier_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    supplier_name = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    address = db.Column(db.Text)
    
    products = db.relationship('Product', backref='supplier', cascade="all, delete")
    purchases = db.relationship('Purchase', backref='supplier', cascade="all, delete")

    # Consturctor method
    def __init__(self, supplier_name: str, phone: str, email: str, address: str = None):
        self.supplier_name = supplier_name
        self.phone = phone
        self.email = email
        self.address = address

    def serialize(self):
        return {
            'supplier_id': self.supplier_id,
            'supplier_name': self.supplier_name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address
        }

# Products Table
class Product(db.Model):
    __tablename__ = 'products'

    product_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    product_name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    reorder_level = db.Column(db.Integer, default=0)
    quantity_in_stock = db.Column(db.Integer, default=0)

    category_id = db.Column(db.Integer, db.ForeignKey('categories.category_id'), nullable=False)
    supplier_id = db.Column(db.Integer, db.ForeignKey('suppliers.supplier_id'), nullable=False)

    order_products = db.relationship('OrderProduct', backref='product', cascade="all, delete")
    purchase_products = db.relationship('PurchaseProduct', backref='product', cascade="all, delete")

    def __init__(self, product_name: str, price, category_id: int, supplier_id: int, description: str = None, reorder_level: int = 0, quantity_in_stock: int = 0):
        self.product_name = product_name
        self.price = price
        self.category_id = category_id
        self.supplier_id = supplier_id
        self.description = description
        self.reorder_level = reorder_level
        self.quantity_in_stock = quantity_in_stock

    def serialize(self):
        return {
            'product_id': self.product_id,
            'product_name': self.product_name,
            'description': self.description,
            'price': float(self.price),
            'reorder_level': self.reorder_level,
            'quantity_in_stock': self.quantity_in_stock,
            'category_id': self.category_id,
            'supplier_id': self.supplier_id
        }

# Customers Table
class Customer(db.Model):
    __tablename__ = 'customers'

    customer_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_name = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    address = db.Column(db.Text)

    orders = db.relationship('Order', backref='customer', cascade="all, delete")

    def __init__(self, customer_name: str, phone: str, email: str, address: str = None):
        self.customer_name = customer_name
        self.phone = phone
        self.email = email
        self.address = address

    def serialize(self):
        return {
            'customer_id': self.customer_id,
            'customer_name': self.customer_name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address
        }

# Orders table
class Order(db.Model):
    __tablename__ = 'orders'    

    order_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    order_date = db.Column(db.Date, default=datetime.date.today)
    status = db.Column(db.String(50), default='Pending')

    customer_id = db.Column(db.Integer, db.ForeignKey('customers.customer_id'), nullable=False)

    order_products = db.relationship('OrderProduct', backref='order', cascade="all, delete")

    def __init__(self, customer_id: int, status: str = 'Pending'):
        self.customer_id = customer_id
        self.status = status

    def serialize(self):
        return {
            'order_id': self.order_id,
            'order_date': self.order_date.isoformat(),
            'status': self.status,
            'customer_id': self.customer_id
        }

# Orders_products table (orders and products table junction)
class OrderProduct(db.Model):
    __tablename__ = 'orders_products'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.order_id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=0)
    discount = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    price = db.Column(db.Numeric(10, 2), nullable=False, default=0)

    def __init__(self, order_id: int, product_id: int, quantity: int, discount=0, price=0):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.discount = discount
        self.price = price

    def serialize(self):
        return {
            'id': self.id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'discount': float(self.discount),
            'price': float(self.price)
        }

# purchases table
class Purchase(db.Model):
    __tablename__ = 'purchases'

    purchase_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    purchase_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    total_amount = db.Column(db.Numeric(12, 2), nullable=False)

    supplier_id = db.Column(db.Integer, db.ForeignKey('suppliers.supplier_id'), nullable=False)

    purchase_products = db.relationship('PurchaseProduct', backref='purchase', cascade="all, delete")

    def __init__(self, supplier_id: int, total_amount):
        self.supplier_id = supplier_id
        self.total_amount = total_amount

    def serialize(self):
        return {
            'purchase_id': self.purchase_id,
            'purchase_date': self.purchase_date.isoformat(),
            'total_amount': float(self.total_amount),
            'supplier_id': self.supplier_id
        }

# purchases_products table (purchases and products tables junction)
class PurchaseProduct(db.Model):
    __tablename__ = 'purchases_products'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    purchase_id = db.Column(db.Integer, db.ForeignKey('purchases.purchase_id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_cost = db.Column(db.Numeric(10, 2), nullable=False)

    def __init__(self, purchase_id: int, product_id: int, quantity: int, unit_cost):
        self.purchase_id = purchase_id
        self.product_id = product_id
        self.quantity = quantity
        self.unit_cost = unit_cost

    def serialize(self):
        return {
            'id': self.id,
            'purchase_id': self.purchase_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'unit_cost': float(self.unit_cost)
        }