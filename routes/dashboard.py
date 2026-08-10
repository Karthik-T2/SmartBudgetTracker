from flask import Blueprint,render_template,session,flash,redirect,url_for
from database.db import db
from models.user import User

dashboard = Blueprint("dashboard",__name__)

@dashboard.route("/dashboard")
def dashboard_page():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    user  = User.query.filter_by(id = user_id).first()

    return render_template("dashboard.html",user = user)