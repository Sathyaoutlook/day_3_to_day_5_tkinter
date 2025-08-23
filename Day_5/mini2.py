import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog

students = []  # (Name, Age, Major)

# ---------- Functions ----------
def add_student():
    name = entry_name.get()
    age = entry_age.get()
    major = entry_major.get()

    if not name or not age or not major:
        messagebox.showwarning("Input Error", "All fields are required")
        return

    try:
        age = int(age)
    except ValueError:
        messagebox.showerror("Invalid Age", "Age must be a number")
        return

    student = (name, age, major)
    students.append(student)
    tree.insert("", tk.END, values=student)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_major.delete(0, tk.END)

def remove_student():
    selected = tree.selection()
    if not selected:
        return
    confirm = messagebox.askyesno("Remove", "Remove selected student(s)?")
    if confirm:
        for item in selected:
            values = tree.item(item, "values")
            students.remove((values[0], int(values[1]), values[2]))
            tree.delete(item)
        clear_details()

def show_details(event):
    selected = tree.selection()
    if not selected:
        return
    values = tree.item(selected[0], "values")
    label_details.config(text=f"Name: {values[0]}\nAge: {values[1]}\nMajor: {values[2]}")

def clear_details():
    label_details.config(text="Select a student to view details.")

def save_file():
    file = filedialog.asksaveasfilename(defaultextension=".txt",
                                        filetypes=[("Text Files", "*.txt")])
    if not file:
        return
    with open(file, "w") as f:
        for s in students:
            f.write(f"{s[0]},{s[1]},{s[2]}\n")
    messagebox.showinfo("Save", f"Records saved to {file}")

def open_file():
    file = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if not file:
        return
    students.clear()
    for item in tree.get_children():
        tree.delete(item)
    with open(file, "r") as f:
        for line in f:
            name, age, major = line.strip().split(",")
            student = (name, int(age), major)
            students.append(student)
            tree.insert("", tk.END, values=student)

def about_app():
    messagebox.showinfo("About", "Student Information Manager\nBuilt with Tkinter")

def edit_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Edit", "Select a student to edit")
        return
    values = tree.item(selected[0], "values")
    edit_popup(values, selected[0])

def edit_popup(values, item_id):
    popup = tk.Toplevel(root)
    popup.title("Edit Student")

    tk.Label(popup, text="Name:").grid(row=0, column=0, padx=5, pady=5)
    e_name = tk.Entry(popup)
    e_name.grid(row=0, column=1, padx=5, pady=5)
    e_name.insert(0, values[0])

    tk.Label(popup, text="Age:").grid(row=1, column=0, padx=5, pady=5)
    e_age = tk.Entry(popup)
    e_age.grid(row=1, column=1, padx=5, pady=5)
    e_age.insert(0, values[1])

    tk.Label(popup, text="Major:").grid(row=2, column=0, padx=5, pady=5)
    e_major = tk.Entry(popup)
    e_major.grid(row=2, column=1, padx=5, pady=5)
    e_major.insert(0, values[2])

    def save_edit():
        try:
            new_age = int(e_age.get())
        except ValueError:
            messagebox.showerror("Invalid Age", "Age must be a number")
            return
        new_student = (e_name.get(), new_age, e_major.get())

        # Update list
        idx = students.index((values[0], int(values[1]), values[2]))
        students[idx] = new_student
        tree.item(item_id, values=new_student)
        popup.destroy()
        clear_details()

    tk.Button(popup, text="Save", command=save_edit).grid(row=3, column=0, columnspan=2, pady=10)

# ---------- GUI ----------
root = tk.Tk()
root.title("Student Information Manager")
root.geometry("800x500")

# --- Menu ---
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
menu_bar.add_cascade(label="File", menu=file_menu)

edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Add", command=add_student)
edit_menu.add_command(label="Delete", command=remove_student)
edit_menu.add_command(label="Edit", command=edit_student)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=about_app)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# --- Toolbar ---
toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
btn_add = tk.Button(toolbar, text="Add", command=add_student)
btn_add.pack(side=tk.LEFT, padx=2, pady=2)
btn_delete = tk.Button(toolbar, text="Remove", command=remove_student)
btn_delete.pack(side=tk.LEFT, padx=2, pady=2)
btn_edit = tk.Button(toolbar, text="Edit", command=edit_student)
btn_edit.pack(side=tk.LEFT, padx=2, pady=2)
toolbar.pack(side=tk.TOP, fill=tk.X)

# --- PanedWindow ---
paned = tk.PanedWindow(root, sashrelief=tk.RAISED)
paned.pack(fill=tk.BOTH, expand=True)

# Left: student list
frame_left = tk.Frame(paned)
cols = ("Name", "Age", "Major")
tree = ttk.Treeview(frame_left, columns=cols, show="headings")
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.pack(fill=tk.BOTH, expand=True)
tree.bind("<<TreeviewSelect>>", show_details)
frame_left.pack(fill=tk.BOTH, expand=True)
paned.add(frame_left, width=400)

# Right: details view
frame_right = tk.Frame(paned)
label_details = tk.Label(frame_right, text="Select a student to view details.", font=("Arial", 12), justify="left")
label_details.pack(padx=10, pady=10, anchor="nw")
paned.add(frame_right, stretch="always")

# Form (bottom)
frame_form = tk.Frame(root, bd=2, relief=tk.GROOVE)
tk.Label(frame_form, text="Name:").grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(frame_form)
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Age:").grid(row=0, column=2, padx=5, pady=5)
entry_age = tk.Entry(frame_form)
entry_age.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_form, text="Major:").grid(row=0, column=4, padx=5, pady=5)
entry_major = tk.Entry(frame_form)
entry_major.grid(row=0, column=5, padx=5, pady=5)

frame_form.pack(fill=tk.X, padx=5, pady=5)

root.mainloop()
