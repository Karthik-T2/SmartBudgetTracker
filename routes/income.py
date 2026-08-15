from flask import Blueprint,render_template,request,redirect,url_for,session,flash
from database.db import db
from models.income import Income
from datetime import datetime

income = Blueprint("income",__name__)

@income.route("/income", methods = ['GET','POST'])
def add_income():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    if request.method == 'POST':
        amount = request.form["amount"]
        source = request.form["source"]
        description = request.form["description"]
        date = request.form["date"]

        income_date = datetime.strptime(date, "%Y-%m-%d").date()

        new_income = Income(amount = amount,source = source, description = description, date = income_date, user_id = session["user_id"])
        db.session.add(new_income)
        db.session.commit()

        flash("Income added successfully!", "success")
        return redirect(url_for("dashboard.dashboard_page"))

    return render_template("add_income.html")