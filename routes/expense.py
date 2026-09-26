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
    
    user_id = session["user_id"]
    
    if request.method == 'POST':
        
        try:
            amount = float(request.form.get("amount"))
        except ValueError:
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("expense.add_expense"))
        if amount <= 0:
            flash("Amount must be greater than zero.", "danger")
            return redirect(url_for("expense.add_expense"))
        
        category = request.form.get("category")
        if not category:
            flash("Please select a category.", "danger")
            return redirect(url_for("expense.add_expense"))
        
        description = request.form.get("description", "")
        
        date = request.form.get("date")
        if not date:
            flash("Please select a date.", "danger")
            return redirect(url_for("expense.add_expense"))

        try:
            expense_date = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            flash("Please enter a valid date." "danger")
            return redirect(url_for("expense.add_expense"))
        
        new_expense = Expense(amount = amount, category = category, description = description, date = expense_date, user_id = user_id)
        db.session.add(new_expense)
        db.session.commit()

        flash("Expense added successfully!", "success")
        return redirect(url_for("dashboard.dashboard_page"))
        

    return render_template("add_expense.html")

@expense.route("/expense/delete/<int:expense_id>")
def delete_expense(expense_id):
    if "user_id" not in session:
        flash("Please log in first.","warning")
        return redirect(url_for("auth.login"))
    
    user_id = session["user_id"]

    expense = Expense.query.filter_by(id = expense_id, user_id = user_id).first()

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
        
    user_id = session["user_id"]
    
    expense = Expense.query.filter_by(id = expense_id, user_id = user_id).first()

    if expense is None:
        flash("Expense not found.","danger")
        return redirect(url_for("transactions.transaction_history"))

    if request.method == 'POST':
        
        try:
            amount = float(request.form.get("amount"))
        except ValueError:
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("expense.edit_expense", expense_id = expense_id))
        if amount <= 0:
            flash("Amount must be greater than 0.", "danger")
            return redirect(url_for("expense.edit_expense", expense_id = expense_id))
        
        category = request.form.get("category")
        if not category:
            flash("Please select a category.", "danger")
            return redirect(url_for("expense.edit_expense", expense_id = expense_id))
        
        description = request.form.get("description")
        
        date = request.form.get("date")
        if not date:
            flash("Please select a date.", "danger")
            return redirect(url_for("expense.edit_expense", expense_id = expense_id))
        
        try:
            expense_date = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            flash("Please enter a valid date.", "danger")
            return redirect(url_for("expense.edit_expense", expense_id = expense_id))

        expense.amount = amount
        expense.category = category
        expense.description = description
        expense.date = expense_date

        db.session.commit()

        flash("Expense updated successfully!", "success")
        return redirect(url_for("transactions.transaction_history"))

    return render_template("edit_expense.html", expense = expense)
    
    