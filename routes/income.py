from datetime import date, datetime

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from database.db import db
from models.income import Income
from routes import dashboard, transactions

income = Blueprint("income",__name__)

@income.route("/income", methods = ['GET','POST'])
def add_income():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))
    
    user_id = session["user_id"]

    if request.method == 'POST':
        
        try:
            amount = float(request.form.get("amount"))
        except (ValueError,TypeError):
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("income.add_income"))
        if amount <=0:
            flash("Amount must be greater than 0", "danger")
            return redirect(url_for("income.add_income"))
        
        source = request.form.get("source")
        if not source:
            flash("Please select a source.", "danger")
            return redirect(url_for("income.add_income"))
        
        description = request.form.get("description", "")
        
        date = request.form.get("date")
        if not date:
            flash("Please select a date", "danger")
            return redirect(url_for("income.add_income"))

        try:
            income_date = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            flash("Please enter a valid date", "danger")
            return redirect(url_for("income.add_income"))

        new_income = Income(amount = amount,source = source, description = description, date = income_date, user_id = user_id)
        db.session.add(new_income)
        db.session.commit()

        flash("Income added successfully!", "success")
        return redirect(url_for("dashboard.dashboard_page"))

    return render_template("add_income.html")

@income.route("/income/delete/<int:income_id>")
def delete_income(income_id):

    if "user_id" not in session:
        flash("Please log in first.","warning")
        return redirect(url_for("auth.login"))
    
    user_id = session["user_id"]

    income = Income.query.filter_by(id = income_id, user_id = user_id).first()

    if income is None:
        flash("Income not found.", "danger")
        return redirect(url_for("transactions.transaction_history"))

    db.session.delete(income)
    db.session.commit()

    flash("Income deleted successfully!", "success")
    return redirect(url_for("transactions.transaction_history"))

@income.route("/income/edit/<int:income_id>", methods = ['GET','POST'])
def edit_income(income_id):

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))
    
    user_id = session["user_id"]

    income = Income.query.filter_by(id = income_id, user_id = user_id).first()

    if income is None:
        flash("Income not found.", "warning")
        return redirect(url_for("transactions.transaction_history"))

    if request.method == 'POST':
        try:
            amount = float(request.form.get("amount"))
        except ValueError:
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("income.edit_income", income_id=income_id))        
        if amount <=0:
            flash("Amount must be greater than zero.", "danger")
            return redirect(url_for("income.edit_income", income_id=income_id))
            
        source = request.form.get("source")
        if not source:
            flash("Please select a source.", "danger")
            return redirect(url_for("income.edit_income", income_id=income_id))
        
        description = request.form.get("description", "")
        
        date = request.form.get("date")
        if not date:
            flash("Please select a date", "danger")
            return redirect(url_for("income.edit_income", income_id=income_id))

        try:
            income_date = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            flash("Please select a valid date", "danger")
            return redirect(url_for("income.edit_income", income_id=income_id))

        income.amount = amount
        income.source = source
        income.description = description
        income.date = income_date

        db.session.commit()

        flash("Income updated successfully.", "success")
        return redirect(url_for("dashboard.dashboard_page"))

    return render_template("edit_income.html", income = income)
    