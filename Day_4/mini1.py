import tkinter as tk
from tkinter import ttk

def draw_shape(event):
    shape = shape_var.get()
    size = int(size_var.get())
    x, y = event.x, event.y
    item = None

    if shape == "Rectangle":
        item = canvas.create_rectangle(x, y, x+1, y+1, outline="blue", width=2)
        animate_shape(item, x, y, size, "rectangle")
    elif shape == "Oval":
        item = canvas.create_oval(x, y, x+1, y+1, outline="green", width=2)
        animate_shape(item, x, y, size, "oval")
    elif shape == "Line":
        item = canvas.create_line(x, y, x+1, y+1, fill="red", width=2)
        animate_shape(item, x, y, size, "line")

    if item:
        listbox_shapes.insert(tk.END, f"{shape} at ({x},{y}), size {size}")

def animate_shape(item, x, y, size, shape_type):
    """Grow the shape gradually to animate"""
    steps = 10
    for step in range(1, steps+1):
        scale = (size * step) // steps
        if shape_type == "rectangle":
            canvas.coords(item, x - scale, y - scale, x + scale, y + scale)
        elif shape_type == "oval":
            canvas.coords(item, x - scale, y - scale, x + scale, y + scale)
        elif shape_type == "line":
            canvas.coords(item, x - scale, y - scale, x + scale, y + scale)
        canvas.update()
        canvas.after(20)  # delay for animation


# GUI Setup
root = tk.Tk()
root.title("Interactive Drawing Pad")
root.geometry("700x500")

# Canvas
canvas = tk.Canvas(root, bg="white", width=500, height=400)
canvas.pack(side=tk.LEFT, padx=10, pady=10)
canvas.bind("<Button-1>", draw_shape)

# Controls frame
control_frame = tk.Frame(root)
control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

# Shape selector
tk.Label(control_frame, text="Select Shape:").pack(pady=5)
shape_var = tk.StringVar(value="Rectangle")
shape_combo = ttk.Combobox(control_frame, textvariable=shape_var, values=["Rectangle", "Oval", "Line"], state="readonly")
shape_combo.pack()

# Size selector
tk.Label(control_frame, text="Size:").pack(pady=5)
size_var = tk.StringVar(value="50")
size_spin = tk.Spinbox(control_frame, from_=10, to=200, textvariable=size_var)
size_spin.pack()

# Shape listbox with scrollbar
tk.Label(control_frame, text="Drawn Shapes:").pack(pady=5)
listbox_frame = tk.Frame(control_frame)
listbox_frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
listbox_shapes = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set, width=30, height=15)
scrollbar.config(command=listbox_shapes.yview)

listbox_shapes.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

root.mainloop()
