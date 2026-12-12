from datetime import datetime
from app import db 

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(225), nullable=False, unique=True)

    # add password_hash column here
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    role = db.Column(db.String(50), nullable=False, server_default="user")

    def to_dict(self):
        # TODO: Return dict WITHOUT password_hash
        return {
            "id":self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at
        }

# TODO 2: Define the Order model
class Order(db.Model):
    __tablename__ = 'orders'
    # YOUR CODE HERE — id, total, user_id columns + products relationship
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete="CASCADE"))
    total = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default="pending")
    ordered_at = db.Column(db.DateTime(timezone=True),server_default=db.func.now())

    items = db.relationship('OrderItem', backref='order', lazy=True)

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

class OrderItem(db.Model):
    __tablename__ = 'order_items'

    id = db.Column(db.Integer, primary_key=True)

    order_id = db.Column(db.Integer, db.ForeignKey('orders.id', ondelete='CASCADE'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False)

    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Numeric, nullable=False)








