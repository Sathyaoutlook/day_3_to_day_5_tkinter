import tkinter as tk

def submit_form():
    name = entry_name.get()
    email = entry_email.get()
    message = text_message.get("1.0", tk.END).strip()

    if not name or not email or not message:
        label_output.config(text="All fields are required!", fg="red")
    elif "@" not in email:
        label_output.config(text="Invalid Email Address!", fg="red")
    else:
        label_output.config(
            text=f"Submitted:\nName: {name}\nEmail: {email}\nMessage: {message}",
            fg="green"
        )

def clear_form():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    text_message.delete("1.0", tk.END)
    label_output.config(text="")  # clear output label


# GUI Setup
root = tk.Tk()
root.title("Contact Us Form")
root.geometry("400x400")

# Labels and Fields
tk.Label(root, text="Name:").pack(pady=5)
entry_name = tk.Entry(root, width=40)
entry_name.pack()

tk.Label(root, text="Email:").pack(pady=5)
entry_email = tk.Entry(root, width=40)
entry_email.pack()

tk.Label(root, text="Message:").pack(pady=5)
text_message = tk.Text(root, width=40, height=5)
text_message.pack()

# Buttons
tk.Button(root, text="Submit", command=submit_form).pack(pady=5)
tk.Button(root, text="Clear", command=clear_form).pack()

# Output Label
label_output = tk.Label(root, text="", font=("Arial", 10), justify="left")
label_output.pack(pady=10)

root.mainloop()
