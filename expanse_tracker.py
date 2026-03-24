import json
import os
import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import matplotlib.pyplot as plt

FILE = "expenses.json"

# Load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add expense
def add_expense():
    try:
        amount = float(amount_entry.get())
        category = category_entry.get()
        desc = desc_entry.get()

        expense = {
            "amount": amount,
            "category": category,
            "description": desc
        }

        data.append(expense)
        save_data(data)

        messagebox.showinfo("Success", "Expense Added ✅")
        clear_fields()

    except:
        messagebox.showerror("Error", "Invalid Input")

# Clear fields
def clear_fields():
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)

# Show expenses
def show_expenses():
    output.delete(1.0, tk.END)
    for exp in data:
        output.insert(tk.END, f"₹{exp['amount']} | {exp['category']} | {exp['description']}\n")

# Show graph
def show_graph():
    if not data:
        messagebox.showwarning("No Data", "No expenses to show")
        return

    category_totals = {}

    for exp in data:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure()
    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

# Main window
app = ttk.Window(themename="darkly")  # 🔥 modern dark theme
app.title("Expense Tracker Pro")
app.geometry("600x500")

data = load_data()

# UI
ttk.Label(app, text="Expense Tracker", font=("Arial", 20)).pack(pady=10)

frame = ttk.Frame(app)
frame.pack(pady=10)

ttk.Label(frame, text="Amount").grid(row=0, column=0)
amount_entry = ttk.Entry(frame)
amount_entry.grid(row=0, column=1)

ttk.Label(frame, text="Category").grid(row=1, column=0)
category_entry = ttk.Entry(frame)
category_entry.grid(row=1, column=1)

ttk.Label(frame, text="Description").grid(row=2, column=0)
desc_entry = ttk.Entry(frame)
desc_entry.grid(row=2, column=1)

ttk.Button(app, text="Add Expense", bootstyle=SUCCESS, command=add_expense).pack(pady=5)
ttk.Button(app, text="Show Expenses", bootstyle=INFO, command=show_expenses).pack(pady=5)
ttk.Button(app, text="Show Graph", bootstyle=WARNING, command=show_graph).pack(pady=5)

output = tk.Text(app, height=10)
output.pack(pady=10)

app.mainloop()
