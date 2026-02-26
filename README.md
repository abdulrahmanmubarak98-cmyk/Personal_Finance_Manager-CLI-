# Personal Finance Manager(CLI)

A simple yet powerful Command Line Personal Finance Manager built with python

This project allows users to record income and expenses store transactions persistently, and analyze their financial activities directly from the terminal.

It was built to strengthen my understanding of:

- Program flow and system thinking
- File handling and JSON storage
- Modular code structure
- Data validation and input handling
- Clean and maintainable architecture

This project helped me move from "just writing code" to truly understanding how system work.

# Features

- Add income transaction
- Add expense transactions
- Persistent data storage using JSON
- View all transaction
- View financial summary (total income, total expenses, balance)
- Modular file structure(main.py, storage.py)

# Tech Stack

- Python 3
- JSON (for data persistence)
- CLI (Command Line Interface)

# Project Structure

|
|----main.py
|---storage.py
saving and loading
|--- data.json
documentation
|----README.md

# How to run

1. Clone the repository
   git clone
   https://github.com/abdulrahmanmubarak98-cmyk/Personal_Finance_Manager-CLI-.git
2. Navigate into the project folder
   cd Finance_Manager
3. Run the program
   python.py

# What I Learned

- Thinking in systems instead of just writing line of code
- Structuring logic before implementation
- Seperating responsibilities across files
- Designing for scalability

This project strengthened my foundation.

# Future Improvements

The current version is functional and stable. However, the following upgrades are planned:

1. Category Summary Analytic
   Add advanced analytics to show:

- Expense breakdown by category
- Income breakdown by category
- Prcentage spending per category
- Highest spending category
  Example output:
  Food: 25,000(35%)
  Transport: 10,000(14%)
  Rent: 30,000(42%)
  This will introduce:
- Aggregation logic
- Dictionary-based counting
- Analytical thinking

2. Edit & Delete Transactions
   Add functionality to:

- Edit a transaction by ID
- Delete a transaction by ID
- Auto generate unique transaction IDs
  This will improve:
- Data manipulation logic
- Validation handling
- Real world usability

3. Convert to OOP (object oriented programming)
   Refactor the project into classes such as:

- Transaction
- Finance Manager
- Storage Manager
  Benefits:
- Cleaner architecture
- Better scalability
- Easier testing
- Industry-level structure
  This will prepare the project for:
- GUI conversion(Tkinter/kivy/Mobile)
- Web Version (Django backend)
- API development

# Long Term Vision

This CLI Finance Manager is just the foundation
Next steps:

- Convert to GUI app
- Convert to Django web app
- Deploy as a real world financial tracking system

Author
Mubarak-Adogu
Python Developer/ Aspiring software and backend developer
