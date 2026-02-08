import json
from datetime import datetime

# JSON file path
json_file = "tasks.json"

# List of task dictionaries
tasks = []

# --------- JSON File Handling ---------
def load_tasks_from_json():
    global tasks
    try:
        with open(json_file, 'r') as file:
            tasks = json.load(file)
        print("Tasks loaded from JSON.")
    except FileNotFoundError:
        print("No existing task file found. Starting with an empty task list.")
        tasks = []
    except json.JSONDecodeError:
        print("JSON file is malformed. Starting fresh.")
        tasks = []

def save_tasks_to_json():
    try:
        with open(json_file, 'w') as file:
            json.dump(tasks, file, indent=4)
        print("Tasks saved to JSON.")
    except Exception as e:
        print(f"Error saving to JSON: {e}")

# --------- CRUD Operations ---------
def add_task():
    try:
        name = input("Enter task name: ")
        description = input("Enter description: ")

        # Validate priority
        while True:
            priority = input("Enter priority (Low/Medium/High): ").capitalize()
            if priority in ["Low", "Medium", "High"]:
                break
            else:
                print("Invalid priority. Please enter Low, Medium, or High.")

        # Validate date input
        while True:
            due_date = input("Enter due date (DD/MM/YYYY): ")
            try:
                due_date_obj = datetime.strptime(due_date, "%d/%m/%Y").date()
                if due_date_obj < datetime.today().date():
                    print("Due date cannot be in the past.")
                else:
                    break
            except ValueError:
                print("Invalid date format. Use DD/MM/YYYY.")
        
        task = {
            "name": name,
            "description": description,
            "priority": priority,
            "due_date": due_date
        }

        tasks.append(task)
        save_tasks_to_json()
        print(f"Task '{name}' added successfully.")
    except Exception as e:
        print(f"Error adding task: {e}")

def view_tasks():
    if not tasks:
        print("No tasks to display.")
        return
    for idx, task in enumerate(tasks, start=1):
        print(f"\nTask #{idx}")
        for key, value in task.items():
            print(f"{key.capitalize()}: {value}")
        print("-" * 20)

def update_task():
    view_tasks()
    if not tasks:
        return
    try:
        task_number = int(input("Enter task number to update: "))
        if 1 <= task_number <= len(tasks):
            task = tasks[task_number - 1]
            print(f"Updating task: {task['name']}")

            new_name = input("Enter new name: ")
            if new_name:
                task['name'] = new_name

            new_description = input("Enter new description: ")
            if new_description:
                task['description'] = new_description

            # Validate priority input
            while True:
                new_priority = input("Enter new priority (Low/Medium/High): ")
                if new_priority == "":
                    break  # Keep existing
                if new_priority.capitalize() in ["Low", "Medium", "High"]:
                    task['priority'] = new_priority.capitalize()
                    break
                else:
                    print("Invalid priority. Please enter Low, Medium, or High.")

            # Validate due date
            while True:
                new_due_date = input("Enter new due date (DD/MM/YYYY): ")
                if new_due_date == "":
                    break  # Keep existing
                try:
                    due_date_obj = datetime.strptime(new_due_date, "%d/%m/%Y").date()
                    if due_date_obj < datetime.today().date():
                        print("Due date cannot be in the past.")
                    else:
                        task['due_date'] = new_due_date
                        break
                except ValueError:
                    print("Invalid date format. Use DD/MM/YYYY.")

            save_tasks_to_json()
            print("Task updated successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks_to_json()
            print(f"Task '{removed_task['name']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# --------- Main Program ---------
if __name__ == "__main__":
    load_tasks_from_json()

    while True:
        print("\n--- JSON Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Try again.")



