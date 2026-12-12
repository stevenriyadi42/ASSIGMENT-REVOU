#from itertools import product
from flask import jsonify, request
from werkzeug.security import generate_password_hash
from app import app, db
from models import Product, User, Category
from sqlalchemy.exc import IntegrityError

@app.route('/')
def home():
    return jsonify({"status":"ok"}), 200

@app.route('/seed')
def seed():
        if Product.query.count() == 0:
            sample_products = [
                Product(seller_id=1, categories_id=1, name='Mechanical Keyboard', price=450000, stock=25),
                Product(seller_id=2, categories_id=1, name='Wireless Mouse', price=150000, stock=40),
                Product(seller_id=3, categories_id=2, name='Casual T-Shirt', price=120000, stock=50),
                Product(seller_id=1, categories_id=9, name='Wheels', price=550000, stock=15),
                Product(seller_id=5, categories_id=3, name='Chocolate Cookies', price=35000, stock=100),
                Product(seller_id=6, categories_id=9, name='Oil', price=250000, stock=20),
                Product(seller_id=1, categories_id=5, name='Office Chair', price=1200000, stock=10),
                Product(seller_id=4, categories_id=6, name='Facial Cleanser', price=85000, stock=35),
                Product(seller_id=9, categories_id=7, name='Game of Thrones', price=175000, stock=30)
            ]
            db.session.add_all(sample_products)
            db.session.commit()
            return jsonify({"message": f"Seeded {len(sample_products)} products"})
        return jsonify({"message": "Products already exist"})

# GET all products
@app.route('/products', methods=['GET'])
def get_products():
    # TODO: Query all products, return as JSON list
    products = Product.query.all()
    return jsonify([product.to_dict() for product in products]), 200

# POST — create a product
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    # TODO: Create a Product instance from 'data', add to session, commit, return 201
    product = Product(
        name = data.get('name'),
        sku = data.get('sku'),
        price = data.get('price'),
        in_stock = data.get('in_stock'),
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({
        "message":"product is added",
        "product": product.to_dict()
        }), 201

# GET one product by ID
@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    # TODO: Fetch product by ID; return 404 if not found
    product = Product.query.get(product_id)
    if product:
        return jsonify(product.to_dict()), 200
    else:
        return jsonify({"error":"product not found"}), 404


# POST /users/register
@app.route('/users/register', methods=['POST'])
def register_user():
    data = request.get_json(silent=True) or {}

    # Validate required fields
    required = ['username', 'email', 'password_hash']
    missing = [field for field in required if not data.get(field)]
    if missing:
        return jsonify({"error": "missing required fields", "fields": missing}), 400

    # password hash is sent from client 
    user = User(
        username=data['username'],
        email=data['email'],        
        password_hash=data['password_hash']
    )
    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError:
        # username or email already exists (unique constraints)
        db.session.rollback()
        return jsonify({"error": "username or email already exists"}), 409
    except Exception:
        db.session.rollback()
        return jsonify({"error": "could not register user"}), 500

    return jsonify({
        "message": "user is registered",
        "user": user.to_dict()
        }), 201

# GET /users/<id>
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"error": "user not found"}), 404
    return jsonify(user.to_dict()), 200

# TODO 1: GET /categories/<category_id>
# Expected response:
# { "id": 1, "name": "Electronics", "products": [{"id": 1, "name": "Wireless Mouse", "price": 29.99}, ...] }
@app.route('/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    category = Category.query.get_or_404(category_id)
    # YOUR CODE HERE
    return jsonify({
        "id": category.id,
        "name": category.name,
        "products": [{
            'id': p.id,
            'name': p.name,
            'price': p.price
            } for p in category.products
            ]
    }), 200