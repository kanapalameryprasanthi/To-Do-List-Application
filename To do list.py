import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x450")

# List to store tasks
tasks = []

# Add task
def add_task():
    task = task_entry.get().strip()

    if task:
        tasks.append(task)
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task.")


# Delete selected task
def delete_task():
    selected = task_listbox.curselection()

    if selected:
        index = selected[0]
        task_listbox.delete(index)
        tasks.pop(index)
    else:
        messagebox.showwarning("Warning", "Please select a task.")


# Clear all tasks
def clear_tasks():
    if tasks:
        tasks.clear()
        task_listbox.delete(0, tk.END)
    else:
        messagebox.showinfo("Info", "There are no tasks to clear.")


# Title
title_label = tk.Label(
    root,
    text="To-Do List",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=15)

# Entry box
task_entry = tk.Entry(root, width=35, font=("Arial", 12))
task_entry.pack(pady=5)

# Add button
add_button = tk.Button(
    root,
    text="Add Task",
    width=15,
    command=add_task
)
add_button.pack(pady=5)

# Listbox
task_listbox = tk.Listbox(
    root,
    width=40,
    height=12,
    font=("Arial", 12)
)
task_listbox.pack(pady=10)

# Delete button
delete_button = tk.Button(
    root,
    text="Delete Task",
    width=15,
    command=delete_task
)
delete_button.pack(pady=5)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear Tasks",
    width=15,
    command=clear_tasks
)
clear_button.pack(pady=5)

# Run application
root.mainloop()