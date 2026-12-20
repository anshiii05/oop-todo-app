import json


class Task:
    def __init__(self, title, priority="medium", due_date="none", completed=False):
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def mark_done(self):
        self.completed = True

    def __str__(self):
        status = "✔️" if self.completed else "❌"
        return f"{status} {self.title} | Priority: {self.priority} | Due: {self.due_date}"


class TaskManager:

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    # Add Task
    def add_task(self, title, priority="medium", due_date="none"):

        task = Task(title, priority, due_date)

        self.tasks.append(task)

        self.save_tasks()

        print("Task added successfully.")

    # View All Tasks
    def view_all(self):

        if len(self.tasks) == 0:
            print("No tasks available.")

        else:
            for i, task in enumerate(self.tasks):
                print(f"{i+1}. {task}")

    # Complete Task
    def complete_task(self, index):

        try:
            self.tasks[index].mark_done()

            self.save_tasks()

            print("Task marked complete.")

        except IndexError:
            print("Invalid task number. Please try again.")

    # Delete Task
    def delete_task(self, index):

        try:
            deleted = self.tasks.pop(index)

            self.save_tasks()

            print(f"Deleted: {deleted.title}")

        except IndexError:
            print("Invalid task number.")

    # Edit Task
    def edit_task(self, index, new_title):

        try:
            self.tasks[index].title = new_title

            self.save_tasks()

            print("Task updated.")

        except IndexError:
            print("Invalid task number.")

    # Clear All Tasks
    def clear_all(self):

        self.tasks.clear()

        self.save_tasks()

        print("All tasks deleted.")

    # Show Pending Tasks
    def show_pending(self):

        pending = [t for t in self.tasks if not t.completed]

        if len(pending) == 0:
            print("No pending tasks.")

        else:
            for i, task in enumerate(pending):
                print(f"{i+1}. {task}")

    # Show High Priority Tasks
    def show_high_priority(self):

        high_priority = [t for t in self.tasks if t.priority == "high"]

        if len(high_priority) == 0:
            print("No high priority tasks.")

        else:
            for i, task in enumerate(high_priority):
                print(f"{i+1}. {task}")

    # Save Tasks to JSON
    def save_tasks(self, filename="tasks.json"):

        data = []

        for task in self.tasks:

            data.append({
                "title": task.title,
                "priority": task.priority,
                "due_date": task.due_date,
                "completed": task.completed
            })

        with open(filename, "w") as f:
            json.dump(data, f, indent=2)

    # Load Tasks from JSON
    def load_tasks(self, filename="tasks.json"):

        try:

            with open(filename, "r") as f:
                data = json.load(f)

            for item in data:

                t = Task(
                    item["title"],
                    item["priority"],
                    item["due_date"]
                )

                t.completed = item["completed"]

                self.tasks.append(t)

        except FileNotFoundError:
            pass


# ---------------- MAIN PROGRAM ---------------- #

manager = TaskManager()

while True:

    print("\n===== TO-DO APP =====")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Edit Task")
    print("6. Show Pending Tasks")
    print("7. Show High Priority Tasks")
    print("8. Clear All Tasks")
    print("9. Exit")

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":

        title = input("Enter task title: ")

        priority = input("Enter priority (low/medium/high): ")

        due_date = input("Enter due date: ")

        manager.add_task(title, priority, due_date)

    # View Tasks
    elif choice == "2":

        manager.view_all()

    # Complete Task
    elif choice == "3":

        manager.view_all()

        try:
            num = int(input("Enter task number to complete: "))

            manager.complete_task(num - 1)

        except ValueError:
            print("Please enter valid number.")

    # Delete Task
    elif choice == "4":

        manager.view_all()

        try:
            num = int(input("Enter task number to delete: "))

            manager.delete_task(num - 1)

        except ValueError:
            print("Please enter valid number.")

    # Edit Task
    elif choice == "5":

        manager.view_all()

        try:
            num = int(input("Enter task number to edit: "))

            new_title = input("Enter new title: ")

            manager.edit_task(num - 1, new_title)

        except ValueError:
            print("Please enter valid number.")

    # Show Pending
    elif choice == "6":

        manager.show_pending()

    # Show High Priority
    elif choice == "7":

        manager.show_high_priority()

    # Clear All
    elif choice == "8":

        confirm = input("Are you sure? yes/no: ")

        if confirm.lower() == "yes":
            manager.clear_all()

    # Exit
    elif choice == "9":

        print("Exiting app...")

        break

    else:
        print("Invalid choice.")   
        