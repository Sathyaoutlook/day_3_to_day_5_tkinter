import tkinter as tk
from tkinter import messagebox

def validate_login():
    username = entry_username.get()
    password = entry_password.get()
    
    if not username or not password:
        label_message.config(text="Please enter both fields!", fg="red")
    elif username == "admin" and password == "1234":  # Example check
        label_message.config(text="Login Successful!", fg="green")
    else:
        label_message.config(text="Invalid Credentials", fg="red")

def clear_fields():
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    label_message.config(text="")  # clear message as well

# GUI setup
root = tk.Tk()
root.title("Login Form")
root.geometry("300x200")

# Labels and Entry widgets
tk.Label(root, text="Username:").pack(pady=5)
entry_username = tk.Entry(root, width=25)
entry_username.pack()

tk.Label(root, text="Password:").pack(pady=5)
entry_password = tk.Entry(root, width=25, show="*")
entry_password.pack()

# Buttons
tk.Button(root, text="Login", command=validate_login).pack(pady=5)
tk.Button(root, text="Clear", command=clear_fields).pack()

# Message label
label_message = tk.Label(root, text="", font=("Arial", 10))
label_message.pack(pady=10)

root.mainloop()
