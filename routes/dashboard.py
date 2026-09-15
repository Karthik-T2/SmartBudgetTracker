from flask import Blueprint, flash, redirect, render_template, session, url_for
from database.db import db
from models.expense import Expense
from models.income import Income
from models.user import User
from models.budget import Budget
from datetime import date
from sqlalchemy import extract

dashboard = Blueprint("dashboard",__name__)

def calculate_monthly_data(user_id):
    today = date.today()
    current_year = today.year
    current_month = today.month
    
    monthly_expenses = Expense.query.filter(
        Expense.user_id == user_id,
        extract("year", Expense.date) == current_year,
        extract("month", Expense.date) == current_month
    ).all()
    
    monthly_incomes = Income.query.filter(
        Income.user_id == user_id,
        extract("year", Income.date) == current_year,
        extract("month", Income.date) == current_month
    ).all()
    
    monthly_expenses_total = sum(expense.amount for expense in monthly_expenses)
    
    monthly_income_total = sum(income.amount for income in monthly_incomes)
    
    monthly_savings = monthly_income_total - monthly_expenses_total
    
    monthly_savings_rate = (
        (monthly_savings/monthly_income_total) * 100 
        if monthly_income_total > 0 
        else 0)
    
    monthly_category_total = {}
        
    for expense in monthly_expenses:
        category = expense.category
            
        if category not in monthly_category_total:
            monthly_category_total[category] = 0
        monthly_category_total[category] += expense.amount
            
    highest_spending_category = None
    highest_spending_amount = 0
        
    if monthly_category_total:
        highest_spending_category = max(monthly_category_total,key=monthly_category_total.get)
        highest_spending_amount = monthly_category_total[highest_spending_category]
    
    monthly_categories = list(monthly_category_total.keys())
    monthly_amounts = list(monthly_category_total.values())
            
    return (
        monthly_expenses,
        monthly_incomes,
        monthly_expenses_total,
        monthly_income_total,
        monthly_savings,
        monthly_category_total,
        monthly_savings_rate,
        highest_spending_category,
        highest_spending_amount,
        monthly_categories,
        monthly_amounts
    )

def calculate_budget_status(user_id, monthly_category_total):
    
    budget_status = []
    
    budgets = Budget.query.filter_by(user_id = user_id).all()
    
    for budget in budgets:
        spent = monthly_category_total.get(budget.category, 0)
        remaining = budget.amount - spent
        
        percentage = (
            (spent / budget.amount) * 100
            if budget.amount > 0
            else 0
        )
        
        progress_percentage = min(percentage, 100)
        
        budget_status.append({
            "category":budget.category,
            "amount":budget.amount,
            "spent":spent,
            "remaining":remaining,
            "percentage":percentage,
            "progress_percentage":progress_percentage
        })
        
    return budget_status

def calculate_totals(expenses, incomes):
    total_expense = sum(expense.amount for expense in expenses)
    total_income = sum(income.amount for income in incomes )
    balance = total_income - total_expense
    
    return total_expense,total_income,balance

@dashboard.route("/dashboard")
def dashboard_page():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    user  = db.session.get(User, user_id)

    all_expenses = Expense.query.filter_by(user_id = user_id).all()
    recent_expenses = Expense.query.filter_by(user_id = user_id).order_by(Expense.date.desc()).limit(5).all()
    recent_incomes = Income.query.filter_by(user_id = user_id).order_by(Income.date.desc()).limit(5).all()
    all_incomes = Income.query.filter_by(user_id = user_id).all()

    total_expense,total_income,balance = calculate_totals(all_expenses, all_incomes)
    
    (
        monthly_expenses,
        monthly_incomes,
        monthly_expenses_total,
        monthly_income_total,
        monthly_savings,
        monthly_category_total,
        monthly_savings_rate,
        highest_spending_category,
        highest_spending_amount,
        monthly_categories,
        monthly_amounts
    ) = calculate_monthly_data(user_id)

    
    budget_status = calculate_budget_status(user_id,monthly_category_total)

    return render_template(
        "dashboard.html",
        user = user,
        expenses = all_expenses,
        total_expense = total_expense,
        total_income = total_income,
        balance = balance,
        recent_expenses = recent_expenses,
        recent_incomes = recent_incomes,
        monthly_incomes = monthly_incomes,
        monthly_expenses = monthly_expenses,
        monthly_expenses_total = monthly_expenses_total,
        monthly_income_total = monthly_income_total,
        monthly_savings = monthly_savings,
        monthly_category_total = monthly_category_total,
        monthly_categories = monthly_categories,
        monthly_amounts = monthly_amounts,
        budget_status = budget_status,
        highest_spending_amount = highest_spending_amount,
        highest_spending_category = highest_spending_category,
        monthly_savings_rate = monthly_savings_rate)
