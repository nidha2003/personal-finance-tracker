import tkinter as tk
from tkinter import ttk, messagebox
from database import add_expense, fetch_expenses   # FIXED

def setup_ui(root):
    root.title("Personal Finance Tracker")
    root.geometry("750x500")
    root.configure(bg="#F2F4F7")

    # Title Label
    title_label = tk.Label(
        root,
        text="💰 Personal Finance Tracker",
        font=("Segoe UI", 20, "bold"),
        bg="#F2F4F7",
        fg="#2F4F4F"
    )
    title_label.pack(pady=15)

    # Frame for input fields
    input_frame = tk.Frame(root, bg="#F2F4F7")
    input_frame.pack(pady=10)

    label_style = ("Segoe UI", 11)
    entry_style = ("Segoe UI", 11)

    tk.Label(input_frame, text="Category:", font=label_style, bg="#F2F4F7")\
        .grid(row=0, column=0, sticky="w")
    category_entry = tk.Entry(input_frame, font=entry_style, width=30)
    category_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(input_frame, text="Amount:", font=label_style, bg="#F2F4F7")\
        .grid(row=1, column=0, sticky="w")
    amount_entry = tk.Entry(input_frame, font=entry_style, width=30)
    amount_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(input_frame, text="Date (YYYY-MM-DD):", font=label_style, bg="#F2F4F7")\
        .grid(row=2, column=0, sticky="w")
    date_entry = tk.Entry(input_frame, font=entry_style, width=30)
    date_entry.grid(row=2, column=1, padx=10, pady=5)

    # ADD BUTTON FUNCTION
    def on_add():
        category = category_entry.get()
        amount = amount_entry.get()
        date = date_entry.get()

        if not category or not amount or not date:
            messagebox.showerror("Error", "All fields are required")
            return

        add_expense(category, amount, date)
        messagebox.showinfo("Success", "Expense added!")

        category_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)

        load_data()

    # Add Expense Button
    add_button = tk.Button(
        root,
        text="Add Expense",
        font=("Segoe UI", 11, "bold"),
        bg="#4CAF50",
        fg="white",
        padx=10,
        pady=5,
        activebackground="#45A049",
        command=on_add
    )
    add_button.pack(pady=10)

    # Table Frame
    table_frame = tk.Frame(root)
    table_frame.pack(pady=10)

    style = ttk.Style()
    style.configure("Treeview", font=("Segoe UI", 11), rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 12, "bold"))
    style.map("Treeview", background=[("selected", "#4CAF50")], foreground=[("selected", "white")])

    expense_table = ttk.Treeview(
        table_frame, columns=("ID", "Category", "Amount"), show="headings", height=12
    )

    expense_table.heading("ID", text="ID")
    expense_table.heading("Category", text="Category")
    expense_table.heading("Amount", text="Amount")

    expense_table.column("ID", width=80, anchor="center")
    expense_table.column("Category", width=200)
    expense_table.column("Amount", width=120, anchor="center")

    expense_table.pack()

    # LOAD DATA FUNCTION
    def load_data():
        for row in expense_table.get_children():
            expense_table.delete(row)

        rows = fetch_expenses()  # FIXED
        for r in rows:
            expense_table.insert("", tk.END, values=r)

    load_data()
