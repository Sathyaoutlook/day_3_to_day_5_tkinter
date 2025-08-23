import tkinter as tk
from tkinter import ttk
import random

race_running = False
paused = False
car1, car2 = None, None
winner_declared = False

def start_race():
    global race_running, paused, car1, car2, winner_declared
    race_running = True
    paused = False
    winner_declared = False

    # Reset cars to starting line
    canvas.coords(car1, 10, 50, 60, 80)
    canvas.coords(car2, 10, 120, 60, 150)

    race_speed = speed_var.get()
    interval = int(interval_var.get())

    def move_cars():
        nonlocal race_speed, interval
        if not race_running or paused:
            return

        dx1 = dx2 = 0
        if race_speed == "Slow":
            dx1, dx2 = 2, 2
        elif race_speed == "Fast":
            dx1, dx2 = 10, 10
        elif race_speed == "Random":
            dx1, dx2 = random.randint(2, 10), random.randint(2, 10)

        canvas.move(car1, dx1, 0)
        canvas.move(car2, dx2, 0)

        x1, _, x1r, _ = canvas.coords(car1)
        x2, _, x2r, _ = canvas.coords(car2)

        if not winner_declared:
            if x1r >= 480 and x2r >= 480:
                declare_winner("Draw")
            elif x1r >= 480:
                declare_winner("Car 1")
            elif x2r >= 480:
                declare_winner("Car 2")

        if race_running and not winner_declared:
            canvas.after(interval, move_cars)

    move_cars()

def declare_winner(winner):
    global race_running, winner_declared
    winner_declared = True
    race_running = False
    listbox_history.insert(tk.END, f"Winner: {winner}")

def toggle_pause(event):
    global paused
    if race_running:
        paused = not paused
        if not paused:  # resume
            start_race()

# GUI Setup
root = tk.Tk()
root.title("Race Car Animation")
root.geometry("700x400")

# Canvas (road)
canvas = tk.Canvas(root, bg="gray", width=500, height=200)
canvas.pack(side=tk.LEFT, padx=10, pady=10)

# Draw road lines
for y in [100]:
    canvas.create_line(0, y, 500, y, fill="white", dash=(10, 5))

# Cars
car1 = canvas.create_rectangle(10, 50, 60, 80, fill="red")
car2 = canvas.create_rectangle(10, 120, 60, 150, fill="blue")

canvas.bind("<Button-1>", toggle_pause)

# Controls
control_frame = tk.Frame(root)
control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

# Speed selection
tk.Label(control_frame, text="Race Speed:").pack(pady=5)
speed_var = tk.StringVar(value="Slow")
speed_combo = ttk.Combobox(control_frame, textvariable=speed_var,
                           values=["Slow", "Fast", "Random"], state="readonly")
speed_combo.pack()

# Interval control
tk.Label(control_frame, text="Animation Interval (ms):").pack(pady=5)
interval_var = tk.StringVar(value="50")
interval_spin = tk.Spinbox(control_frame, from_=10, to=200, textvariable=interval_var)
interval_spin.pack()

# Start button
tk.Button(control_frame, text="Start Race", command=start_race).pack(pady=10)

# Race history with scrollbar
tk.Label(control_frame, text="Race History:").pack(pady=5)
listbox_frame = tk.Frame(control_frame)
listbox_frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
listbox_history = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set, width=30, height=10)
scrollbar.config(command=listbox_history.yview)

listbox_history.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

root.mainloop()
