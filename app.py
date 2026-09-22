from flask import Flask
import os
from database.db import db
from routes.auth import auth
from routes.dashboard import dashboard
from routes.expense import expense
from routes.home import home
from routes.income import income
from routes.transactions import transactions
from routes.budget import budget


app = Flask(__name__)

# Configs
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///budget.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")

# Extensions
db.init_app(app)

# Registering blueprint
app.register_blueprint(home)
app.register_blueprint(auth)
app.register_blueprint(dashboard)
app.register_blueprint(expense)
app.register_blueprint(income)
app.register_blueprint(transactions)
app.register_blueprint(budget)



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)