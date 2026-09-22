from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from database.db import db
from models.budget import Budget

budget = Blueprint("budget", __name__)

@budget.route("/budget", methods = ["GET","POST"])
def add_budget():
    
    if "user_id" not in session:
        flash("Please log in first", "warning")
        return redirect(url_for("auth.login"))
    
    user_id = session["user_id"]
    
    budgets = Budget.query.filter_by(
        user_id=user_id
    ).all()
    
    if request.method == "POST":
        
        category = request.form.get("category")
        if not category:
            flash("Please select a category.", "danger")
            return redirect(url_for("budget.add_budget"))
        
        try:
            amount = float(request.form.get("amount"))
        except (ValueError, TypeError):
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("budget.add_budget"))
        if amount <=0:
            flash("Amount must be greater than zero.", "danger")
            return redirect(url_for("budget.add_budget"))

        existing_budget = Budget.query.filter_by(
            category = category,
            user_id = user_id
        ).first()
        
        if existing_budget:
            existing_budget.amount = amount
        else:
            new_budget = Budget(
                category = category,
                amount = amount,
                user_id = user_id
            )
            db.session.add(new_budget)
    
        db.session.commit()
    
        flash("Budget added successfully", "success")
        return redirect(url_for("dashboard.dashboard_page"))
    
    return render_template("add_budget.html", budgets = budgets)

@budget.route("/budget/delete/<int:budget_id>")
def delete_budget(budget_id):
    
    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))
    user_id = session["user_id"]
    
    budget = Budget.query.filter_by(
        id=budget_id,
        user_id=user_id
    ).first()
    
    if budget is None:
        flash("Budget not found.", "danger")
        return redirect(url_for("budget.add_budget"))
    
    db.session.delete(budget)
    db.session.commit()
    
    flash("Budget deleted successfully!", "success")
    return redirect(url_for("budget.add_budget"))

@budget.route("/budget/edit/<int:budget_id>", methods = ["GET", "POST"])
def edit_budget(budget_id):
    
    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))
    user_id = session["user_id"]
    
    budget = Budget.query.filter_by(id = budget_id, user_id = user_id).first()
    
    if budget is None:
        flash("Budget not found.", "danger")
        return redirect(url_for("budget.add_budget"))
    
    if request.method == "POST":
        category = request.form.get("category")
        if not category:
            flash("Please select a category.", "danger")
            return redirect(url_for("budget.edit_budget", budget_id = budget_id))
        try:
            amount = float(request.form.get("amount"))
        except (ValueError, TypeError):
            flash("Please enter a valid amount.", "danger")
            return redirect(url_for("budget.edit_budget", budget_id = budget_id))
        if amount <=0:
            flash("Amount must be greater than zero.", "danger")
            return redirect(url_for("budget.edit_budget", budget_id = budget_id))
            
        budget.category = category
        budget.amount = amount
        
        db.session.commit()
        
        flash("Budget updated successfully.","success")
        return redirect(url_for("budget.add_budget"))
    
    return render_template("edit_budget.html", budget = budget)
        

