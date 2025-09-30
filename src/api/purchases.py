from flask import Blueprint, jsonify, abort, request
from ..models import db, Purchase
import sqlalchemy

#from mymodel import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('purchases', __name__, url_prefix = '/purchases')

# Purchases Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    purchases = Purchase.query.all() # ORM performs SELECT query
    result = []
    for p in purchases:
        result.append(p.serialize()) # build list of purchases as dictionaries
    return jsonify(result) # return JSON response

# Show purchases endpoint
@bp.route('/<int:purchase_id>', methods=['GET'])
def show(purchase_id: int):
    p = Purchase.query.get_or_404(purchase_id)
    return jsonify(p.serialize())

# Create purchase endpoint
@bp.route('', methods=['POST'])
def create():
    # construct purchase
    p = Purchase(
        supplier_id=request.json['supplier_id'],
        purchase_date=request.json['purchase_date'],
        total_amount=request.json['total_amount']
    )
    db.session.add(p) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(p.serialize())

# Delete purchase endpoint
@bp.route('/<int:purchase_id>', methods=['DELETE'])
def delete(purchase_id: int):
    p = Purchase.query.get_or_404(purchase_id)
    try:
        db.session.delete(p) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update purchase endpoint
@bp.route('/<int:purchase_id>', methods=['PATCH', 'PUT'])
def update(purchase_id: int):
    p = Purchase.query.get_or_404(customer_id)
    
    if 'supplier_id' in request.json:
        return abort(400)
    else:
        p.supplier_id = request.json['supplier_id']
        p.purchase_date = request.json['purchase_date']
        p.total_amount = request.json['total_amount']
    
    try:
        db.session.commit() # save the updated data
        return jsonify(p.serialize())
    except:
        # something went wrong :(
        return jsonify(False)