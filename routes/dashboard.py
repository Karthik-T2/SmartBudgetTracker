from flask import Blueprint, flash, redirect, render_template, session, url_for

from database.db import db
from models.expense import Expense
from models.income import Income
from models.user import User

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
    recent_incomes = Income.query.filter_by(user_id = user_id).order_by(Income.date.desc()).limit(5).all()
    incomes = Income.query.filter_by(user_id = user_id).all()

    total_expense = sum(expense.amount for expense in expenses)
    total_income = sum(income.amount for income in incomes )
    balance = total_income - total_expense

    return render_template(
        "dashboard.html",
        user = user,
        expenses = expenses,
        total_expense = total_expense,
        total_income = total_income,
        balance = balance,
        recent_expense = recent_expense,
        recent_incomes = recent_incomes)
