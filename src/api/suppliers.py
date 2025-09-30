from flask import Blueprint, jsonify, abort, request
from ..models import db, Supplier
import sqlalchemy

#from mymodel import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('suppliers', __name__, url_prefix = '/suppliers')

# Suppliers Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    suppliers = Supplier.query.all() # ORM performs SELECT query
    result = []
    for s in suppliers:
        result.append(s.serialize()) # build list of Categories as dictionaries
    return jsonify(result) # return JSON response

# Show Suppliers endpoint
@bp.route('/<int:supplier_id>', methods=['GET'])
def show(supplier_id: int):
    s = Supplier.query.get_or_404(supplier_id)
    return jsonify(s.serialize())

# Create Supplier endpoint
@bp.route('', methods=['POST'])
def create():
    # req body must contain supplier_name
    if 'supplier_name' not in request.json:
        return abort(400)
    
    # construct supplier
    s = Supplier(
        supplier_name=request.json['supplier_name'],
        phone=request.json['phone'],
        email=request.json['email'],
        address=request.json['address']
    )
    db.session.add(s) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(s.serialize())

# Delete supplier endpoint
@bp.route('/<int:supplier_id>', methods=['DELETE'])
def delete(supplier_id: int):
    s = Supplier.query.get_or_404(supplier_id)
    try:
        db.session.delete(s) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update supplier endpoint
@bp.route('/<int:supplier_id>', methods=['PATCH', 'PUT'])
def update(supplier_id: int):
    s = Supplier.query.get_or_404(supplier_id)
    
    if 'supplier_name' in request.json:
        return abort(400)
    else:
        s.supplier_name = request.json['supplier_name']
        s.phone = request.json['phone']
        s.email = request.json['email']
        s.address = request.json['address']

    try:
        db.session.commit() # save the updated data
        return jsonify(s.serialize())
    except:
        # something went wrong :(
        return jsonify(False)