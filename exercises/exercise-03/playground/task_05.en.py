import tkinter as tk

# ==================================================
# APPLICATION DATA
# ==================================================

# Each task is a record: {"text": "...", "done": False}
tasks = []

# ==================================================
# Task 5.1 – Adding to data
# ==================================================

# TODO: adding stores a record in the data instead of inserting into the list directly

# ==================================================
# Task 5.2 – Refreshing the view from data
# ==================================================

# TODO: one function clears the list and renders every row from the data:
#       [ ] for an incomplete and [x] for a completed task

# ==================================================
# APPLICATION WINDOW
# ==================================================

# Copy the window and functions from the previous tasks here from your own solution.
root = tk.Tk()
root.title("My tasks")

# mainloop() is the last statement: the window waits for user events.
root.mainloop()
