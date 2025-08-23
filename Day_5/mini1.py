import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import csv

expenses = []
categories = ["Food", "Transport", "Shopping", "Bills"]

def add_expense():
    amount = entry_amount.get()
    category = category_var.get()
    note = entry_note.get()

    if not amount or not category:
        messagebox.showwarning("Input Error", "Please enter amount and category")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Invalid Input", "Amount must be a number")
        return

    expenses.append((amount, category, note))
    tree.insert("", tk.END, values=(amount, category, note))
    update_summary()
    entry_amount.delete(0, tk.END)
    entry_note.delete(0, tk.END)

def delete_expense():
    selected = tree.selection()
    if not selected:
        return
    confirm = messagebox.askyesno("Delete", "Are you sure you want to delete selected expense(s)?")
    if confirm:
        for item in selected:
            values = tree.item(item, "values")
            expenses.remove((float(values[0]), values[1], values[2]))
            tree.delete(item)
        update_summary()

def clear_all():
    confirm = messagebox.askyesno("Clear All", "Clear all expenses?")
    if confirm:
        expenses.clear()
        for item in tree.get_children():
            tree.delete(item)
        update_summary()

def export_file():
    file = filedialog.asksaveasfilename(defaultextension=".csv",
                                        filetypes=[("CSV Files", "*.csv"), ("Text Files", "*.txt")])
    if not file:
        return

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Amount", "Category", "Note"])
        for exp in expenses:
            writer.writerow(exp)
    messagebox.showinfo("Export", f"Expenses exported to {file}")

def about_app():
    messagebox.showinfo("About", "Personal Expense Tracker\nBuilt with Tkinter")

def add_category():
    new_cat = simpledialog.askstring("New Category", "Enter category name:")
    if new_cat and new_cat not in categories:
        categories.append(new_cat)
        listbox_categories.insert(tk.END, new_cat)
        category_combo["values"] = categories

def update_summary():
    total = sum(exp[0] for exp in expenses)
    label_summary.config(text=f"Total: ${total:.2f}")

# --- GUI Setup ---
root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("800x500")

# --- Menu ---
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Export", command=export_file)
menu_bar.add_cascade(label="File", menu=file_menu)

edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Clear All", command=clear_all)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=about_app)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# --- Toolbar ---
toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
btn_add = tk.Button(toolbar, text="Add", command=add_expense)
btn_add.pack(side=tk.LEFT, padx=2, pady=2)
btn_delete = tk.Button(toolbar, text="Delete", command=delete_expense)
btn_delete.pack(side=tk.LEFT, padx=2, pady=2)
btn_category = tk.Button(toolbar, text="Add Category", command=add_category)
btn_category.pack(side=tk.LEFT, padx=2, pady=2)
toolbar.pack(side=tk.TOP, fill=tk.X)

# --- PanedWindow ---
paned = tk.PanedWindow(root, sashrelief=tk.RAISED)
paned.pack(fill=tk.BOTH, expand=True)

# Left: Categories
frame_left = tk.Frame(paned)
listbox_categories = tk.Listbox(frame_left)
for cat in categories:
    listbox_categories.insert(tk.END, cat)
listbox_categories.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
paned.add(frame_left, width=150)

# Right: Transactions
frame_right = tk.Frame(paned)
paned.add(frame_right, stretch="always")

# Entry form (top)
frame_form = tk.Frame(frame_right, bd=2, relief=tk.GROOVE)
tk.Label(frame_form, text="Amount:").grid(row=0, column=0, padx=5, pady=5)
entry_amount = tk.Entry(frame_form)
entry_amount.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Category:").grid(row=0, column=2, padx=5, pady=5)
category_var = tk.StringVar()
category_combo = ttk.Combobox(frame_form, textvariable=category_var, values=categories, state="readonly")
category_combo.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_form, text="Note:").grid(row=0, column=4, padx=5, pady=5)
entry_note = tk.Entry(frame_form)
entry_note.grid(row=0, column=5, padx=5, pady=5)

frame_form.pack(fill=tk.X, padx=5, pady=5)

# List view (middle)
frame_list = tk.Frame(frame_right)
cols = ("Amount", "Category", "Note")
tree = ttk.Treeview(frame_list, columns=cols, show="headings")
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack(fill=tk.BOTH, expand=True)
frame_list.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# Summary (bottom)
frame_summary = tk.Frame(frame_right, bd=2, relief=tk.SUNKEN)
label_summary = tk.Label(frame_summary, text="Total: $0.00", font=("Arial", 12, "bold"))
label_summary.pack()
frame_summary.pack(fill=tk.X, padx=5, pady=5)

root.mainloop()
