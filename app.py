import os 
from dotenv import load_dotenv
load_dotenv("database.env")

from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate 

app = Flask(__name__)
app.json.sort_keys = False

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("database_url")  
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

migrate = Migrate(app, db)

from models import Product, User, Order, Category
import routes



##if __name__ == '__main__': #kepakai kalau dijalankan pakai python app.py, tapi kalau pakai flask run, tidak perlu
   #app.run(debug=True)




