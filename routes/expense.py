from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from database.db import db
from models.expense import Expense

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

@expense.route("/expense/delete/<int:expense_id>")
def delete_expense(expense_id):
    if "user_id" not in session:
        flash("Please log in first." "warning")
        return redirect(url_for("auth.login"))

    expense = Expense.query.filter_by(id = expense_id, user_id = session["user_id"]).first()

    if expense is None:
        flash("Expense not found.","danger")
        return redirect(url_for("transactions.transaction_history"))

    db.session.delete(expense)
    db.session.commit()

    flash("Expense deleted successfully.", "success")
    return redirect(url_for("transactions.transaction_history"))

@expense.route("/expense/edit/<int:expense_id>", methods = ['GET', 'POST'])
def edit_expense(expense_id):
    if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("auth.login"))
    
    expense = Expense.query.filter_by(id = expense_id, user_id = session["user_id"]).first()

    if expense is None:
        flash("Expense not found.","danger")
        return redirect(url_for("transactions.transaction_history"))

    if request.method == 'POST':
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        date = request.form["date"]
        expense_date = datetime.strptime(date, "%Y-%m-%d").date()

        expense.amount = amount
        expense.category = category
        expense.description = description
        expense.date = expense_date

        db.session.commit()

        flash("Expense updated successfully!", "success")
        return redirect(url_for("transactions.transaction_history"))

    return render_template("edit_expense.html", expense = expense)
    
    