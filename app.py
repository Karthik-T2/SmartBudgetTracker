from flask import Flask, render_template
from flask import Flask, request
from database.db import db
from models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask import flash, redirect, url_for

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///budget.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "change-this-to-a-random-secret-key"

db.init_app(app)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register", methods = ['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm-password"]

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email address already registered", "danger")
            return render_template("register.html")

        hashed_password = generate_password_hash(password)

        user = User(name = name,email = email,password = hashed_password) 
        db.session.add(user)
        db.session.commit()

        flash("Account created successfully!", "success")
        return redirect(url_for("login"))
    
    return render_template("register.html")

    
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)