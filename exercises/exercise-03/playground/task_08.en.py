import tkinter as tk

# ==================================================
# APPLICATION DATA
# ==================================================

# Each task is a record: {"text": "...", "done": False}
tasks = []

# ==================================================
# Task 8.1 – Removing from data
# ==================================================

# TODO: Delete removes the selected task from data and refreshes the view

# ==================================================
# Task 8.2 – Checking edge cases
# ==================================================

# TODO: in the window, test deleting the first, last and only row
#       and then adding a new task

# ==================================================
# APPLICATION WINDOW
# ==================================================

# Copy the window and functions from the previous tasks here from your own solution.
root = tk.Tk()
root.title("My tasks")

# mainloop() is the last statement: the window waits for user events.
root.mainloop()
