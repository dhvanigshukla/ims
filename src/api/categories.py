from flask import Blueprint, jsonify, abort, request
#from ..models import db, Category
import sqlalchemy

from ..model import db, Category, Supplier, Product, Customer, Order, OrderProduct, Purchase, PurchaseProduct

'''app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost:5432/yourdb'
db.init_app(app)
'''

bp = Blueprint('categories', __name__, url_prefix = '/categories')

# Categories Index endpoint
@bp.route('', methods=['GET']) # decorator takes path and list of HTTP verbs
def index():
    categories = Category.query.all() # ORM performs SELECT query
    result = []
    for c in categories:
        result.append(c.serialize()) # build list of Categories as dictionaries
    return jsonify(result) # return JSON response

# Show Categories endpoint
@bp.route('/<int:category_id>', methods=['GET'])
def show(category_id: int):
    c = Category.query.get_or_404(category_id)
    return jsonify(c.serialize())

# Create Category endpoint
@bp.route('', methods=['POST'])
def create():
    # req body must contain category_name
    if 'category_name' not in request.json:
        return abort(400)
    
    # construct Category
    c = Category(
        category_name=request.json['category_name'],
        description=request.json['description']
    )
    db.session.add(c) # prepare CREATE statement
    db.session.commit() # execute CREATE statement
    return jsonify(c.serialize())

# Delete Category endpoint
@bp.route('/<int:category_id>', methods=['DELETE'])
def delete(category_id: int):
    c = Category.query.get_or_404(category_id)
    try:
        db.session.delete(c) # prepare DELETE statement
        db.session.commit() # execute DELETE statement
        return jsonify(True)
    except:
        # something went wrong :(
        return jsonify(False)

# Update Category endpoint
@bp.route('/<int:category_id>', methods=['PATCH', 'PUT'])
def update(category_id: int):
    c = Category.query.get_or_404(category_id)
    
    if 'category_name' in request.json:
        return abort(400)
    else:
        c.category_name = request.json['category_name']
        c.description = request.json['description']

    try:
        db.session.commit() # save the updated data
        return jsonify(c.serialize())
    except:
        # something went wrong :(
        return jsonify(False)

'''
# Liked Tweets endpoint
@bp.route('/<int:id>/liked_tweets', methods=['GET'])
def liked_tweets(id: int):
    u = User.query.get_or_404(id)
    result = []
    for t in u.liked_tweets:
        result.append(t.serialize())
    return jsonify(result)
'''