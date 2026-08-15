from flask import render_template
from flask import request
from database.db import db
from models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask import flash, redirect, url_for, session
from flask import Blueprint

auth = Blueprint("auth",__name__)

@auth.route("/login", methods = ['GET','POST'])
def login():
    if request.method == 'POST':
                email = request.form["email"]
                password = request.form["password"]
        
                user = User.query.filter_by(email=email).first()
                
                if user is None:
                    flash("Email not found.", "danger")
                    return render_template("login.html")
                
                if check_password_hash(user.password, password):
                    session["user_id"] = user.id
                    flash("Login Successful", "success")
                    return redirect(url_for('dashboard.dashboard_page'))
                    
                else:
                    flash("Incorrect password.", "danger")
                    return render_template("login.html")
                    
    return render_template("login.html")

@auth.route("/register", methods = ['GET','POST'])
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
        return redirect(url_for("auth.login"))
    
    return render_template("register.html")

@auth.route("/logout")
def logout():
    session.pop("user_id",None)
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))