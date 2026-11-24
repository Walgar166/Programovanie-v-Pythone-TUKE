import tkinter as tk

# ==================================================
# APPLICATION DATA
# ==================================================

# Each task is a record: {"text": "...", "done": False}
tasks = []

# ==================================================
# Task 7.1 – Toggling the state
# ==================================================

# TODO: Done toggles the state of the selected task and refreshes the list from data

# ==================================================
# Task 7.2 – Keeping the selection
# ==================================================

# TODO: keep the same row selected after the refresh (selection_set)

# ==================================================
# APPLICATION WINDOW
# ==================================================

# Copy the window and functions from the previous tasks here from your own solution.
root = tk.Tk()
root.title("My tasks")

# mainloop() is the last statement: the window waits for user events.
root.mainloop()
