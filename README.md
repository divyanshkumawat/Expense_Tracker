# Expense_Tracker
A CLI-based Expense Tracker built with Python using JSON for persistent storage.

# CLI Expense Tracker (Python)

A simple command-line Expense Tracker built in Python that stores expenses persistently using a JSON file.

## Features
- **Add Multiple Items:** Continuously add items with quantity and price per item; auto-calculates `qty * price`.
- **Delete Items:** Remove single items, multiple items at once (e.g., `1,3`), or clear all items (`all`).
- **Display Expenses:** View a formatted list of saved items along with the grand total.
- **Persistent Storage:** Automatically saves and loads data from `expenses.json`.
- **Input Validation:** Handles blank inputs, invalid numbers, empty files, and missing JSON files without crashing.

## How to Run
1. Make sure you have Python 3 installed.
2. Clone or download this repository.
3. Run the script in your terminal:
   ```bash
   python project1.py
