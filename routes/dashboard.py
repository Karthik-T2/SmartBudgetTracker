from flask import Blueprint,render_template,session,flash,redirect,url_for
from database.db import db
from models.user import User
from models.expense import Expense
from models.income import Income

dashboard = Blueprint("dashboard",__name__)

@dashboard.route("/dashboard")
def dashboard_page():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    user  = User.query.filter_by(id = user_id).first()

    expenses = Expense.query.filter_by(user_id = user_id).all()
    recent_expense = Expense.query.filter_by(user_id = user_id).order_by(Expense.date.desc()).limit(5).all()
    incomes = Income.query.filter_by(user_id = user_id).all()
    
    total_expense = sum(expense.amount for expense in expenses)
    total_income = sum(income.amount for income in incomes ) 
    balance = total_income - total_expense

    return render_template(
        "dashboard.html",
        user = user,
        expenses = recent_expense,
        total_expense = total_expense,
        total_income = total_income,
        balance = balance)