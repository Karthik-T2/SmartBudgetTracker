from flask import Blueprint, render_template, url_for, redirect, flash, session
from models.expense import Expense
from models.income import Income

transactions = Blueprint("transactions", __name__)


@transactions.route("/transactions")
def transaction_history():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    expenses = Expense.query.filter_by(user_id=user_id).all()
    incomes = Income.query.filter_by(user_id=user_id).all()
    transactions = []

    for expense in expenses:
        transactions.append(
            {   
                "id": expense.id,
                "date": expense.date,
                "type": "Expense",
                "category": expense.category,
                "description": expense.description,
                "amount": expense.amount
            }
        )

    for income in incomes:
        transactions.append(
            {
                "id": income.id,
                "date": income.date,
                "type": "Income",
                "category": income.source,
                "description": income.description,
                "amount": income.amount
            }
        )

    transactions.sort(key=lambda x: x["date"], reverse=True)

    return render_template("transactions.html", transactions = transactions)
