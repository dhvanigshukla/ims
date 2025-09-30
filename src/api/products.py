from flask import Blueprint, jsonify, abort, request
from ..models import db, Product, Category, Supplier
import sqlalchemy

#from mymodel import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('products', __name__, url_prefix = '/products')

# Products Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    products = Product.query.all() # ORM performs SELECT query
    result = []
    for p in products:
        result.append(p.serialize()) # build list of Categories as dictionaries
    return jsonify(result) # return JSON response

# Show products endpoint
@bp.route('/<int:product_id>', methods=['GET'])
def show(product_id: int):
    p = Product.query.get_or_404(product_id)
    return jsonify(p.serialize())

# Create Supplier endpoint
@bp.route('', methods=['POST'])
def create():
    # req body must contain product_name
    if 'product_name' not in request.json:
        return abort(400)
    
    # construct product
    p = Product(
        product_name=request.json['product_name'],
        description=request.json['description'],
        price=request.json['price'],
        reorder_level=request.json['reorder_level'],
        quantity_in_stock=request.json['quantity_in_stock'],
        category_id=request.json['category_id'],
        supplier_id=request.json['supplier_id']
    )
    db.session.add(p) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(p.serialize())

# Delete product endpoint
@bp.route('/<int:product_id>', methods=['DELETE'])
def delete(product_id: int):
    p = Product.query.get_or_404(product_id)
    try:
        db.session.delete(p) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update product endpoint
@bp.route('/<int:product_id>', methods=['PATCH', 'PUT'])
def update(product_id: int):
    p = Product.query.get_or_404(product_id)
    
    if 'product_name' in request.json:
        return abort(400)
    else:
        p.product_name = request.json['supplier_name']
        p.description = request.json['description']
        p.price = request.json['price']
        p.reorder_level = request.json['reorder_level']
        p.quantity_in_stock = request.json['quantity_in_stock']
        p.category_id = request.json['category_id']
        p.supplier_id = request.json['supplier_id']

    try:
        db.session.commit() # save the updated data
        return jsonify(p.serialize())
    except:
        # something went wrong :(
        return jsonify(False)