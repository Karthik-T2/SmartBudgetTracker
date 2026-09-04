from database.db import db

class Budget(db.Model):
    __tablename__ = "budgets"
    
    id = db.Column(db.Integer, primary_key = True)
    category = db.Column(db.String(100), nullable = False)
    amount = db.Column(db.Float, nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable = False)