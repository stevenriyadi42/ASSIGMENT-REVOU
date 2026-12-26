from datetime import datetime
from app import db 

# Correctly defines the User model with all required fields: id, username, email (marked as unique), password_hash, and created_at with a default current timestamp.
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(225), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    role = db.Column(db.String(50), nullable=False, server_default="user")

    def to_dict(self):
        return {
            "id":self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at,
            "role": self.role
        }

# Correctly defines the association table using db.Table() with the appropriate foreign key columns referencing both the orders and products tables. 

order_items = db.Table(
    'order_items',
    db.Column('id', db.Integer, primary_key=True),
    db.Column('order_id', db.Integer, db.ForeignKey('orders.id'), primary_key=True),
    db.Column('product_id', db.Integer, db.ForeignKey('products.id'), primary_key=True),
    db.Column('quantity', db.Integer, nullable=False),
    db.Column('unit_price', db.Numeric, nullable=False)
    )

# Successfully runs the migration and applies it without errors, with the association table verified as created in pgAdmin


# TODO 2: Define the Order model
class Order(db.Model):
    __tablename__ = 'orders'
    # YOUR CODE HERE — id, total, user_id columns + products relationship
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete="CASCADE"))
    total = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default="pending")
    ordered_at = db.Column(db.DateTime(timezone=True),server_default=db.func.now())

    items = db.relationship('Product', secondary=order_items, backref='orders', lazy=True)

class Category(db.Model):
    __tablename__ = 'categories'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    products = db.relationship('Product', backref='category', lazy=True)

class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    categories_id = db.Column(db.Integer,db.ForeignKey("categories.id", onupdate="CASCADE"),nullable=False)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Numeric, nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    # # TODO 2: Add category_id ForeignKey column here
    # category.id = db.column(db.Integer, db.ForeignKey('categories.id', nullable=True))

    def to_dict(self):
        # TODO: Return a dict with all column values
      return {
          "seller_id": self.seller_id,
          "categories_id": self.categories_id,
          "name": self.name,
          "category": self.category.name if self.category else None,
          "price": self.price,
          "stock": self.stock
          }



# with app.app_context()
# ##    db.create_all() 






