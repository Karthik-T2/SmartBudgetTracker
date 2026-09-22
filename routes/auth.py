from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from database.db import db
from models.user import User

auth = Blueprint("auth",__name__)

@auth.route("/login", methods = ['GET','POST'])
def login():
    if request.method == 'POST':
        
                email = request.form.get("email").strip().lower()
                password = request.form.get("password")
                
                if not email or not password:
                    flash("Please enter both email and password.", "danger")
                    return redirect(url_for("auth.login"))
        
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
        
        name = request.form.get("name", "").strip()
        if not name:
            flash("Please enter your name.", "danger")
            return redirect(url_for("auth.register"))
        
        email = request.form.get("email", "").strip().lower()
        if not email:
            flash("Please enter your email.", "danger")
            return redirect(url_for("auth.register"))
        
        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Please enter a valid email address.", "danger")
            return redirect(url_for("auth.register"))
        
        password = request.form.get("password")
        confirm_password = request.form.get("confirm-password", "")
        
        if not password:
            flash("Please enter a password.", "danger")
            return redirect(url_for("auth.register"))
        
        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return redirect(url_for("auth.register"))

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