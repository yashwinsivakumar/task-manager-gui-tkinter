# List to store tasks
tasks = []

# File path to store tasks
file_name = "task manager.txt"

import datetime
# Add task function with date validation in DD/MM/YYYY format
def add_task():
    try:
        task_name = input("Enter the task name: ")
        description = input("Enter task description: ")
        priority = input("Enter task priority (low/medium/high): ")
        
        # Loop until a valid future date is entered in DD/MM/YYYY format
        while True:
            task_due_date = input("Enter task due date (DD/MM/YYYY): ")
            try:
                due_date = datetime.datetime.strptime(task_due_date, "%d/%m/%Y").date()
                if due_date < datetime.date.today():
                    print("The due date cannot be in the past! Enter a valid Date")
                else:
                    break  # Valid future date
            except ValueError:
                print("Invalid date format.")
        
        task = {
            'task_name': task_name,
            'description': description,
            'priority': priority,
            'due_date': task_due_date
        }

        tasks.append(task)
        save_tasks_to_file()  # Save tasks to file after adding
        print(f"Task '{task_name}' added successfully.")

    except Exception as error:
        print(f"Error adding task: {error}")

def view_tasks():
    try:
        if tasks:
            task_number = 1  # Start with task #1
            for task in tasks:
                print(f"Task #{task_number}")
                print(f"Name: {task['task_name']}")
                print(f"Description: {task['description']}")
                print(f"Priority: {task['priority']}")
                print(f"Due Date: {task['due_date']}")
                print("-" * 20)
                task_number += 1  # Increment the task number for the next task
        else:
            print("No tasks available.")
    except Exception as error:
        print(f"Error viewing tasks: {error}")


# Update task function with date validation in DD/MM/YYYY format
def update_task():
    try:
        view_tasks()
        if tasks:
            task_number = int(input("Enter the task number you want to update: "))
            if 1 <= task_number <= len(tasks):
                task = tasks[task_number - 1]
                print(f"Updating task: {task['task_name']}")

                task['task_name'] = input(f"Enter new task name (current: {task['task_name']}): ") or task['task_name']
                task['description'] = input(f"Enter new description (current: {task['description']}): ") or task['description']
                task['priority'] = input(f"Enter new priority(low/medium/high) (current: {task['priority']}): ") or task['priority']

                # Loop until a valid future date is entered in DD/MM/YYYY format
                while True:
                    task_due_date = input(f"Enter new due date (current: {task['due_date']}): ") or task['due_date']
                    try:
                        due_date = datetime.datetime.strptime(task_due_date, "%d/%m/%Y").date()
                        if due_date < datetime.date.today():
                            print("Please enter a valid future date. The due date cannot be in the past.")
                        else:
                            task['due_date'] = task_due_date  # Valid future date
                            break
                    except ValueError:
                        print("Invalid date format. Please use the format DD/MM/YYYY.")
                
                save_tasks_to_file()  # Save tasks to file after update
                print(f"Task '{task['task_name']}' updated successfully.")
            else:
                print("Invalid task number.")
        else:
            print("No tasks to update.")
    except ValueError:
        print("Please enter a valid number for the task.")
    except Exception as error:
        print(f"Error updating task: {error}")

def delete_task():
    try:
        view_tasks()
        if tasks:
            task_number = int(input("Enter the task number you want to delete: "))
            if 1 <= task_number <= len(tasks):
                task = tasks.pop(task_number - 1)
                save_tasks_to_file()  # Save tasks to file after deletion
                print(f"Task '{task['task_name']}' deleted successfully.")
            else:
                print("Invalid task number.")
        else:
            print("No tasks to delete.")
    except ValueError:
        print("Please enter a valid number for the task.")
    except Exception as error:
        print(f"Error deleting task: {error}")

# File handling functions for saving and loading tasks
def load_tasks_from_file():
    try:
        tasks = []
        with open(file_name, 'r') as file:
            lines = file.readlines()
            task = {}
            for line in lines:
                line = line.strip()
                if line.startswith("task -"):
                    if task:  # Save previous task if it's there
                        tasks.append(task)
                    task = {'task_name': line[7:].strip()}  
                elif line.startswith("task description -"):
                    task['description'] = line[19:].strip()  
                elif line.startswith("priority -"):
                    task['priority'] = line[11:].strip()  
                elif line.startswith("Due date -"):
                    task['due_date'] = line[10:].strip()  

            if task:  # Add the last task if exists
                tasks.append(task)

        return tasks
    except FileNotFoundError:
        print("No tasks file found. Starting with an empty task list.")
        return []
    except Exception as error:
        print(f"Error loading tasks from file: {error}")
        return []

def save_tasks_to_file():
    try:
        with open(file_name, 'w') as file:
            for task in tasks:
                file.write(f"task - {task['task_name']}\n")
                file.write(f"task description - {task['description']}\n")
                file.write(f"priority - {task['priority']}\n")
                file.write(f"Due date - {task['due_date']}\n")
                file.write("\n")  
    except Exception as error:
        print(f"Error saving tasks to file: {error}")

# Main program loop
if __name__ == "__main__":
    try:
        tasks = load_tasks_from_file()  # Load tasks from file at the start
    except Exception as error:
        print(f"Error loading tasks at startup: {error}")
        tasks = []  # Initialize an empty list if file loading fails

    while True:
        try:
            print("\nPersonal Task Manager")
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
                print("Program exited! Thank You.")
                break
            else:
                print("Invalid choice. Please select again.")
        except Exception as error:
            print(f"Unexpected error: {error}")

