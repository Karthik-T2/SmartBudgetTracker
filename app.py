from flask import Flask, render_template
from flask import Flask, request
from database.db import db
from models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask import flash, redirect, url_for, session
from routes.home import home
from routes.auth import auth
from routes.dashboard import dashboard

app = Flask(__name__)
# Registering blueprint
app.register_blueprint(home)
app.register_blueprint(auth)
app.register_blueprint(dashboard)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///budget.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "change-this-to-a-random-secret-key"


db.init_app(app)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)