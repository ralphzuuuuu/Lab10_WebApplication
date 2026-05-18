from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()


class User(UserMixin, db.Model):
    __tablename__ = 'users'  # optional but good practice

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)

    def __repr__(self):
        return f'<User {self.email}>'


class Student(db.Model):
    __tablename__ = 'students'  # optional but good practice

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)

    def __repr__(self):
        return f'<Student {self.full_name}>'
    
from app import app
from models import db, Student

with app.app_context():

    # Add sample students
    sample_students = [
        Student(full_name="Adam Markush Mandapat", email="adammarkush@gmail.com"),
        Student(full_name="Jeff Gerald Timbak", email="Timbak123@gmail.com"),
        Student(full_name="Pong Fabela", email="Pongskiemalapot@gmail.com")
    ]


    # Fetch and display students
    all_students = Student.query.all()
    for s in all_students:
        print(f"{s.id}: {s.full_name} ({s.email})")