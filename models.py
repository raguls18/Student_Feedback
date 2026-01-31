from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)   


class Details(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reg_no = db.Column(db.String(20))
    name = db.Column(db.String(100))
    year = db.Column(db.String(10))
    dept = db.Column(db.String(50))
    staff = db.Column(db.String(100))
    course = db.Column(db.String(100))
    feedback = db.Column(db.Text)
