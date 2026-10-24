# SmartBudgetTracker

A web-based personal finance application built with Python and Flask to help users manage their income, expenses, budgets, and savings.

1. Project Overview

Smart Budget Tracker allows users to track their financial activities through a web interface. It provides a dashboard to view financial summaries and tools to manage income, expenses, and budgets.

2. Technologies Used

Python — application logic

Flask — web application framework

SQLite — database

SQLAlchemy — database interaction

HTML, CSS, JavaScript — user interface

Bootstrap 5 — responsive design

3. Project Structure

The project contains multiple files and folders because it is organized into separate modules.

app.py — main application entry point

routes/ — application routes and page logic

models/ — database models

database/ — database configuration and related code

templates/ — HTML templates for the web pages

static/ — CSS, JavaScript, icons, and other static assets

4. Requirements

To run this project locally, you need:

Python 3.10 or a compatible version

pip (Python package installer)

A web browser

Flask and the other Python dependencies must be installed to run the application. You do not need to install a separate SQLite server.

5. How to Run the Project

Step 1: Extract the ZIP file

Extract the submitted ZIP folder to a location on your computer.

Step 2: Open a terminal

Open a terminal or command prompt inside the extracted SmartBudgetTracker project folder.

requirements.txt — required Python packages

.gitignore — files excluded from Git tracking

Step 3: Create a virtual environment (recommended)

Linux/macOS:

python3 -m venv .venv
source .venv/bin/activate

Windows:

py -m venv .venv
.venv\Scripts\activate

Step 4: Install dependencies

Run:

python -m pip install -r requirements.txt

Step 5: Start the application

Run:

python app.py

If the application starts successfully, the terminal will display a local address, usually something like http://127.0.0.1:5000/.

Open that address in your web browser to use the application.
