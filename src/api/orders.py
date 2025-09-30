from flask import Blueprint, jsonify, abort, request
from ..models import db, Order
import sqlalchemy

#from mymodel import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('orders', __name__, url_prefix = '/orders')

# Orders Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    orders = Order.query.all() # ORM performs SELECT query
    result = []
    for o in orders:
        result.append(o.serialize()) # build list of orders as dictionaries
    return jsonify(result) # return JSON response

# Show orders endpoint
@bp.route('/<int:order_id>', methods=['GET'])
def show(order_id: int):
    o = Order.query.get_or_404(order_id)
    return jsonify(o.serialize())

# Create orders endpoint
@bp.route('', methods=['POST'])
def create():
    
    # construct order
    o = Order(
        order_date=request.json['order_date'],
        customer_id=request.json['customer_id'],
        status=request.json['status']
    )
    db.session.add(o) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(o.serialize())

# Delete product endpoint
@bp.route('/<int:order_id>', methods=['DELETE'])
def delete(ordert_id: int):
    o = Order.query.get_or_404(order_id)
    try:
        db.session.delete(o) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update product endpoint
@bp.route('/<int:order_id>', methods=['PATCH', 'PUT'])
def update(order_id: int):
    o = Order.query.get_or_404(order_id)
    
    o.order_date = request.json['order_date']
    o.customer_id = request.json['customer_id']
    o.status = request.json['status']

    try:
        db.session.commit() # save the updated data
        return jsonify(o.serialize())
    except:
        # something went wrong :(
        return jsonify(False)