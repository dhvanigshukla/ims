from flask import Blueprint, jsonify, abort, request
from ..models import db, Customer
import sqlalchemy

#from mymodel import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('customers', __name__, url_prefix = '/customers')

# Customers Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    customers = Customer.query.all() # ORM performs SELECT query
    result = []
    for c in customers:
        result.append(c.serialize()) # build list of customers as dictionaries
    return jsonify(result) # return JSON response

# Show Suppliers endpoint
@bp.route('/<int:customer_id>', methods=['GET'])
def show(customer_id: int):
    c = Customer.query.get_or_404(customer_id)
    return jsonify(c.serialize())

# Create customer endpoint
@bp.route('', methods=['POST'])
def create():
    # req body must contain customer_name
    if 'customerr_name' not in request.json:
        return abort(400)
    
    # construct customer
    c = Customer(
        customer_name=request.json['customer_name'],
        phone=request.json['phone'],
        email=request.json['email'],
        address=request.json['address']
    )
    db.session.add(c) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(c.serialize())

# Delete customer endpoint
@bp.route('/<int:customer_id>', methods=['DELETE'])
def delete(customer_id: int):
    c = Customer.query.get_or_404(customer_id)
    try:
        db.session.delete(c) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update customer endpoint
@bp.route('/<int:customer_id>', methods=['PATCH', 'PUT'])
def update(customer_id: int):
    c = Customer.query.get_or_404(customer_id)
    
    if 'customer_name' in request.json:
        return abort(400)
    else:
        c.customer_name = request.json['customer_name']
        c.phone = request.json['phone']
        c.email = request.json['email']
        c.address = request.json['address']

    try:
        db.session.commit() # save the updated data
        return jsonify(c.serialize())
    except:
        # something went wrong :(
        return jsonify(False)