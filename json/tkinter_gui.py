import tkinter as tk
from tkinter import ttk
import json
from datetime import datetime

# JSON file path
json_file = "tasks.json"

def load_tasks():
    try:
        with open(json_file, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def filter_tasks(name_query, priority_filter, due_date_filter, task_list):
    name_query = name_query.lower().strip()
    filtered = []

    for task in task_list:
        match = True
        if name_query and name_query not in task['name'].lower():
            match = False
        if priority_filter != "All" and task['priority'] != priority_filter:
            match = False
        if due_date_filter:
            try:
                filter_date = datetime.strptime(due_date_filter, "%d/%m/%Y").date()
                task_date = datetime.strptime(task["due_date"], "%d/%m/%Y").date()
                if task_date != filter_date:
                    match = False
            except ValueError:
                continue
        if match:
            filtered.append(task)

    return filtered

def sort_by_name(task_list):
    return sorted(task_list, key=lambda t: t['name'].lower())

def sort_by_priority(task_list):
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    return sorted(task_list, key=lambda t: priority_order.get(t["priority"], 99))

def sort_by_due_date(task_list):
    return sorted(task_list, key=lambda t: datetime.strptime(t["due_date"], "%d/%m/%Y"))

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.root.geometry("900x600")
        self.tasks = load_tasks()
        self.filtered_tasks = self.tasks.copy()
        self.setup_gui()
        self.populate_tree(self.filtered_tasks)

    def setup_gui(self):
        filter_frame = tk.LabelFrame(self.root, text="Filter Tasks")
        filter_frame.pack(pady=10, fill=tk.X, padx=10)

        tk.Label(filter_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.name_entry = tk.Entry(filter_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(filter_frame, text="Priority:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.priority_filter = ttk.Combobox(filter_frame, values=["All", "High", "Medium", "Low"], state="readonly")
        self.priority_filter.current(0)
        self.priority_filter.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(filter_frame, text="Due Date (DD/MM/YYYY):").grid(row=0, column=4, padx=5, pady=5, sticky="e")
        self.due_date_entry = tk.Entry(filter_frame)
        self.due_date_entry.grid(row=0, column=5, padx=5, pady=5)

        self.filter_button = tk.Button(filter_frame, text="Filter", command=self.perform_filter, bg="#add8e6")
        self.filter_button.grid(row=0, column=6, padx=10)

        sort_frame = tk.Frame(self.root)
        sort_frame.pack(pady=5)

        self.sort_buttons = {}

        self.sort_buttons["name"] = tk.Button(sort_frame, text="Sort by Name", command=self.sort_name)
        self.sort_buttons["name"].pack(side=tk.LEFT, padx=10)

        self.sort_buttons["priority"] = tk.Button(sort_frame, text="Sort by Priority", command=self.sort_priority)
        self.sort_buttons["priority"].pack(side=tk.LEFT, padx=10)

        self.sort_buttons["due"] = tk.Button(sort_frame, text="Sort by Due Date", command=self.sort_due_date)
        self.sort_buttons["due"].pack(side=tk.LEFT, padx=10)

        tree_frame = tk.Frame(self.root)
        tree_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        tree_scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree = ttk.Treeview(
            tree_frame,
            columns=("Name", "Description", "Priority", "Due Date"),
            show="headings",
            yscrollcommand=tree_scroll_y.set
        )
        tree_scroll_y.config(command=self.tree.yview)

        self.tree.heading("Name", text="Name", anchor="w")
        self.tree.heading("Description", text="Description", anchor="w")
        self.tree.heading("Priority", text="Priority", anchor="center")
        self.tree.heading("Due Date", text="Due Date", anchor="center")

        self.tree.column("Name", anchor="w", width=180, stretch=False)
        self.tree.column("Description", anchor="w", width=300, stretch=False)
        self.tree.column("Priority", anchor="center", width=100, stretch=False)
        self.tree.column("Due Date", anchor="center", width=120, stretch=False)

        self.tree.pack(fill=tk.BOTH, expand=True)

    def populate_tree(self, task_list):
        self.tree.delete(*self.tree.get_children())
        for task in task_list:
            self.tree.insert("", tk.END, values=(
                task["name"],
                task["description"],
                task["priority"],
                task["due_date"]
            ))

    def perform_filter(self):
        self.reset_button_colors()
        self.filter_button.config(bg="#add8e6")  # Keep filter button blue
        name_query = self.name_entry.get()
        priority = self.priority_filter.get()
        due_date = self.due_date_entry.get()

        self.filtered_tasks = filter_tasks(name_query, priority, due_date, self.tasks)
        self.populate_tree(self.filtered_tasks)

    def reset_button_colors(self):
        for btn in self.sort_buttons.values():
            btn.config(bg="SystemButtonFace")
        self.filter_button.config(bg="#add8e6")  # Reset filter button to light blue

    def sort_name(self):
        self.reset_button_colors()
        self.filtered_tasks = sort_by_name(self.filtered_tasks)
        self.populate_tree(self.filtered_tasks)
        self.sort_buttons["name"].config(bg="#add8e6")

    def sort_priority(self):
        self.reset_button_colors()
        self.filtered_tasks = sort_by_priority(self.filtered_tasks)
        self.populate_tree(self.filtered_tasks)
        self.sort_buttons["priority"].config(bg="#ffa07a")

    def sort_due_date(self):
        self.reset_button_colors()
        self.filtered_tasks = sort_by_due_date(self.filtered_tasks)
        self.populate_tree(self.filtered_tasks)
        self.sort_buttons["due"].config(bg="#90ee90")

# Main loop
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()





