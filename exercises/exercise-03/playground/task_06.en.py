import tkinter as tk

# ==================================================
# APPLICATION DATA
# ==================================================

# Each task is a record: {"text": "...", "done": False}
tasks = []

# ==================================================
# Task 6.1 – Reading the selection
# ==================================================

# TODO: find the index of the selected row (curselection)

# ==================================================
# Task 6.2 – Actions without a selection
# ==================================================

# TODO: Done and Delete without a selection end without an error and without changing data

# ==================================================
# APPLICATION WINDOW
# ==================================================

# Copy the window and functions from the previous tasks here from your own solution.
root = tk.Tk()
root.title("My tasks")

# mainloop() is the last statement: the window waits for user events.
root.mainloop()
