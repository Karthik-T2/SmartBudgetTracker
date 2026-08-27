from database.db import db


class Income(db.Model):

    __tablename__ = "income"

    id = db.Column(db.Integer, primary_key = True)
    amount = db.Column(db.Float, nullable = False)
    source = db.Column(db.String(100), nullable = False)
    date = db.Column(db.Date, nullable = False)
    description = db.Column(db.String(200), nullable = True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))