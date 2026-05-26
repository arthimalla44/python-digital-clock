from tkinter import *
from time import strftime
import random

# Create main window
root = Tk()

root.title("Premium Neon Digital Clock")

# Fullscreen mode
root.attributes('-fullscreen', True)

# Background color
root.configure(bg="black")

# Neon colors
colors = [
    "#39FF14",   # Neon Green
    "#00FFFF",   # Cyan
    "#FFAA00",   # Orange
    "#FF1493",   # Pink
    "#FFFF00"    # Yellow
]

# Main Frame
frame = Frame(root, bg="black")
frame.place(relx=0.5, rely=0.5, anchor="center")

# Date Label
date_label = Label(
    frame,
    font=("Helvetica", 40, "bold"),
    bg="black",
    fg="white"
)

date_label.pack(pady=20)

# Time Label
time_label = Label(
    frame,
    font=("Helvetica", 120, "bold"),
    bg="black",
    fg="#39FF14"
)

time_label.pack(pady=30)

# Footer Label
footer_label = Label(
    frame,
    text="Designed & Developed using Python",
    font=("Arial", 16),
    bg="black",
    fg="gray"
)

footer_label.pack(pady=10)

# Exit Instruction
exit_label = Label(
    root,
    text="Press ESC to Exit",
    font=("Arial", 12),
    bg="black",
    fg="gray"
)

exit_label.pack(side=BOTTOM, pady=15)

# Function to update time
def update_time():

    # Current Time
    current_time = strftime('%I:%M:%S %p')

    # Current Date
    current_date = strftime('%A, %d %B %Y')

    # Update labels
    time_label.config(
        text=current_time,
        fg=random.choice(colors)
    )

    date_label.config(text=current_date)

    # Refresh every second
    root.after(1000, update_time)

# Exit fullscreen using ESC key
def exit_app(event):
    root.destroy()

root.bind("<Escape>", exit_app)

# Start clock
update_time()

# Run app
root.mainloop()
