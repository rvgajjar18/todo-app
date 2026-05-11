import tkinter as tk

root = tk.Tk()
root.title("Python To-Do App")
root.geometry("400x500")
root.configure(bg="#f7f0fc")


tasks = []

#------------FUNCTIONS------------

TASK_FILE = "tasks.txt"

def save_tasks():
    with open(TASK_FILE, "w", encoding="utf-8") as file:

        tasks = listbox.get(0, tk.END)

        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            for line in file:
                task = line.strip()

                listbox.insert(tk.END, task)

                index = listbox.size() - 1

                if task.startswith("✔ "):
                    listbox.itemconfig(index, fg="green")

    except FileNotFoundError:
        pass                        

def add_task(event=None):
    task = entry.get().strip()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

    elif task == "":
        return    
    
    save_tasks()

def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]

        listbox.delete(index)

        save_tasks()    


def mark_done():

    selected = listbox.curselection()

    if not selected:
        return

    index = selected[0]

    task = listbox.get(index)

    if task.startswith("✔ "):
        return

    updated_task = "✔ " + task

    listbox.delete(index)

    listbox.insert(index, updated_task)

    listbox.itemconfig(index, fg="green")

    save_tasks()
      


#----------UI------------

title = tk.Label(root, text="Taks Manager", font=("popins",16), bg="#f7f0fc")
title.pack(pady=10)

entry = tk.Entry(root, width=30, font=("popins",15), bd=0)
entry.pack(ipady=5)
entry.insert(0, "Enter a task...")

def clear_placeholder(event):
    if entry.get() == "Enter a task...":
        entry.delete(0, tk.END)

def add_placeholder(event):
    if entry.get() == "":
        entry.insert(0, "Enter a task...")  


BG_COLOR = "#f7f0fc"
PRIMARY = "#4a90e2"
DANGER = "#e74c3c"
SUCCESS = "#2ecc71"
TEXT = "#2c3e50"


btn_frame = tk.Frame(root, bg=BG_COLOR)
btn_frame.pack(pady=25,)

tk.Button(btn_frame, text="Add Task", bg=PRIMARY, fg="white", command=add_task, bd=0, width=12).grid(row=0, column=0, padx=5, ipady=5)
tk.Button(btn_frame, text="Delete", bg=DANGER, fg="white", command=delete_task, bd=0, width=12).grid(row=0, column=1, padx=5, ipady=5)
tk.Button(btn_frame, text="Done", bg=SUCCESS, fg="white", command=mark_done, bd=0, width=12).grid(row=0, column=2, padx=5, ipady=5)

frame = tk.Frame(root)
frame.pack(padx=20, pady=7, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame)

listbox = tk.Listbox(
    frame,
    font=("popins", 18),
    bd=0,
    highlightthickness=0,
    selectbackground="#d6eaff",
    activestyle="none",
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=listbox.yview)

scrollbar.pack(side="right", fill="y")
listbox.pack(side="left", fill="both", expand=True)

load_tasks()

entry.bind("<Return>", lambda event: add_task())
entry.bind("<FocusIn>", clear_placeholder)
entry.bind("<FocusOut>", add_placeholder)
# entry.focus()
root.mainloop()
