from database.db import db


class Expense(db.Model):

    __tablename__ = "expense"
    
    id = db.Column(db.Integer, primary_key = True)
    amount = db.Column(db.Float, nullable = False)
    category = db.Column(db.String(100), nullable = False)
    description = db.Column(db.String(200), nullable = True)
    date = db.Column(db.Date, nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))