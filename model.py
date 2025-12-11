#Импорт
from flask import Flask, render_template, request, redirect, session
#Подключение библиотеки баз данных
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

app = Flask(__name__)
#Задаем секретный ключ для работы session
app.secret_key = 'my_top_secret_123'
#Подключение SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
#Создание db
db = SQLAlchemy(app)
#Создание таблицы

class Card(db.Model):
    #Создание полей
    #id
    price = db.Column(db.Float, nullable=False)
    title = db.Column(db.String(100), nullable=False)
    grade = db.Column(db.Float, nullable=False)
    brand = db.Column(db.String(70), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    subcategory = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    image = db.Column(db.String(), nullable=False)
    sizes = db.Column(db.String, nullable=False)

    id = db.Column(db.Integer, primary_key=True)
    
class User(UserMixin,db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(20),unique=True, nullable=False)
    password = db.Column(db.String(50), nullable=False)