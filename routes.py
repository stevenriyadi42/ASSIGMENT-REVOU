#from itertools import product
from flask import jsonify, request
from werkzeug.security import generate_password_hash
from app import app, db
from models import Product, User, Category
from sqlalchemy.exc import IntegrityError

    
# Hardcoded product data is structured as a list of dictionaries with consistent and meaningful keys (e.g., id, name, price)#

products = [
    {"id": 1, "seller_id": 1, "categories_id": 1, "name": 'Mechanical Keyboard', "price": 450000, "stock": 25},
    {"id": 2, "seller_id": 2, "categories_id": 1, "name": 'Wireless Mouse', "price": 150000, "stock": 40},
    {"id": 3, "seller_id": 3, "categories_id": 2, "name": 'Casual T-Shirt', "price": 120000, "stock": 50},
    {"id": 4, "seller_id": 1, "categories_id": 9, "name": 'Wheels', "price": 550000, "stock": 15},
    {"id": 5, "seller_id": 5, "categories_id": 3, "name": 'Chocolate Cookies', "price": 35000, "stock": 100},
    {"id": 6, "seller_id": 6, "categories_id": 9, "name": 'Oil', "price": 250000, "stock": 20},
    {"id": 7, "seller_id": 1, "categories_id": 5, "name": 'Office Chair', "price": 1200000, "stock": 10},
    {"id": 8, "seller_id": 4, "categories_id": 6, "name": 'Facial Cleanser', "price": 85000, "stock": 35},
    {"id": 9, "seller_id": 9, "categories_id": 7, "name": 'Game of Thrones', "price": 175000, "stock": 30}
    ]  

@app.route('/')
def home():
    return jsonify({"status":"ok"}), 200

# Defines a route for listing all products that returns the full hardcoded list as a proper JSON response using jsonify()

@app.route('/allproducts')
def show_products():
    if products:
        return jsonify({"products": products}), 200
    return jsonify({"error": "No products available"}), 404

#Defines a route for retrieving a single product by ID that correctly filters the hardcoded list and returns the matching product as a JSON response.

@app.route('/allproducts/<int:id>', methods=['GET'])
def filter_products(id):
    for product in products:
        if product["id"] == id:
            return jsonify(product), 200
    return jsonify({"error": f"product id:{id} not found"}), 404

# Implements a register route that accepts user input, creates a new User instance, and saves it using db.session.add() and db.session.commit()

@app.route('/users/register', methods=['POST'])
def register_user():
    data= request.get_json(silent=True) or {}

    required = ['name', 'username', 'email', 'password']
    missing= [field for field in required if not data.get(field)]
    if missing:
        return jsonify({"error": "missing required fields", "fields": missing}), 400
    
    user = User(
        name=data['name'],
        username=data['username'],
        email=data['email'],        
        password_hash=generate_password_hash(data['password'])
    )
    
    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError as e:
        db.session.rollback()
        print("INTEGRITY ERROR:", repr(e.orig))
        return jsonify({"error": "username or email already exists"}), 409
    except Exception as e:
        db.session.rollback()
        print("GENERAL ERROR:", repr(e)),
        return jsonify({"error": "could not register user"}), 500

    return jsonify({
        "message": "user is registered",
        "user": user.to_dict()
        }), 201

@app.route('/users/<int:id>', methods=['GET'])
def filter_users(id):
    user= User.query.get(id)
    
    if user:
        return jsonify(
        {"message": f"found a user with id:{id}",
         "user": user.to_dict()
        }), 200
    return jsonify({"error": "user not found"}), 404

# Inserts sample data linking at least one order to multiple products through the association table, demonstrating a working many-to-many relationship. 



###################################################

@app.route('/seed', methods=['POST'])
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
            try:
                db.session.add_all(sample_products)
                db.session.commit()

            except Exception as e:
                db.session.rollback()
                return jsonify({"error": "Failed to seed products", "details": str(e)}), 500
            
            return jsonify({"message": f"Seeded {len(sample_products)} products"})
        return jsonify({"message": "Products already exist"})



# POST — create a product
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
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

# TODO 1: GET /categories/<category_id>
# { "id": 1, "name": "Electronics", "products": [{"id": 1, "name": "Wireless Mouse", "price": 29.99}, ...] }
@app.route('/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    category = Category.query.get_or_404(category_id)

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

