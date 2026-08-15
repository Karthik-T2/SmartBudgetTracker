from flask import Blueprint,render_template,request,redirect,url_for,session,flash
from database.db import db
from models.expense import Expense
from datetime import datetime

expense = Blueprint("expense",__name__)

@expense.route('/expense',methods = ['GET','POST'])
def add_expense():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))
    
    if request.method == 'POST':
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        date = request.form["date"]

        expense_date = datetime.strptime(date, "%Y-%m-%d").date()

        new_expense = Expense(amount = amount, category = category, description = description, date = expense_date, user_id = session["user_id"])
        db.session.add(new_expense)
        db.session.commit()

        flash("Expense added successfully!", "success")
        return redirect(url_for("dashboard.dashboard_page"))
        

    return render_template("add_expense.html")