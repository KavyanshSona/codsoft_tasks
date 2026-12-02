"""Professional To-Do List Manager - CodSoft Python Internship Project."""
import csv
import os
from datetime import date

DATA_FILE = "tasks_data.csv"


class Task:
    """Stores the details of a single task."""

    def __init__(self, task_id, title, description, priority, due_date,
                 completed=False, created_at=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority          # High, Medium, Low
        self.due_date = due_date
        self.completed = completed
        self.created_at = created_at or date.today().isoformat()


def read_int(prompt):
    """Keeps asking until the user enters a valid whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


class TodoManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1
        print("=" * 40)
        print("  PROFESSIONAL TO-DO LIST MANAGER v3.0")
        print("  CODSOFT PYTHON INTERNSHIP PROJECT")
        print("=" * 40)
        self.load_from_file()

    # ---------------- file handling ----------------
    def save_to_file(self):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            for t in self.tasks:
                writer.writerow([t.id, t.title, t.description, t.priority,
                                 t.due_date, int(t.completed), t.created_at])

    def load_from_file(self):
        if not os.path.exists(DATA_FILE):
            return
        max_id = 0
        with open(DATA_FILE, newline="") as f:
            for row in csv.reader(f):
                if len(row) < 7:
                    continue
                task = Task(int(row[0]), row[1], row[2], row[3], row[4],
                            row[5] == "1", row[6])
                self.tasks.append(task)
                max_id = max(max_id, task.id)
        self.next_id = max_id + 1
        print(f"{len(self.tasks)} saved task(s) loaded from {DATA_FILE}.")

    # ---------------- operations ----------------
    def add_task(self):
        title = input("Enter Task Title: ")
        description = input("Enter Description: ")
        priority = input("Enter Priority (High/Medium/Low): ").capitalize()
        due_date = input("Enter Due Date (YYYY-MM-DD): ")
        task = Task(self.next_id, title, description, priority, due_date)
        self.next_id += 1
        self.tasks.append(task)
        self.save_to_file()
        print(f"Task Added Successfully with ID: {task.id}")

    def view_all_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        line = "-" * 84
        print("\n" + line)
        print(f"{'ID':<5}{'Title':<16}{'Priority':<10}{'Due Date':<12}"
              f"{'Status':<9}Description")
        print(line)
        for t in self.tasks:
            status = "DONE" if t.completed else "PENDING"
            print(f"{t.id:<5}{t.title[:14]:<16}{t.priority:<10}"
                  f"{t.due_date:<12}{status:<9}{t.description}")
        print(line)

    def mark_complete(self):
        self.view_all_tasks()
        task_id = read_int("Enter ID to mark complete: ")
        for t in self.tasks:
            if t.id == task_id:
                t.completed = True
                self.save_to_file()
                print(f"Task {task_id} marked as DONE!")
                return
        print("Task ID not found!")

    def delete_task(self):
        self.view_all_tasks()
        task_id = read_int("Enter ID to delete: ")
        remaining = [t for t in self.tasks if t.id != task_id]
        if len(remaining) < len(self.tasks):
            self.tasks = remaining
            self.save_to_file()
            print("Task deleted!")
        else:
            print("ID not found!")

    def search_task(self):
        key = input("Enter keyword to search: ").lower()
        found = False
        for t in self.tasks:
            if key in t.title.lower() or key in t.description.lower():
                status = "Done" if t.completed else "Pending"
                print(f"Found -> ID:{t.id} Title:{t.title} Status:{status}")
                found = True
        if not found:
            print("No matching task found.")

    def filter_by_priority(self):
        p = input("Enter priority to filter (High/Medium/Low): ").lower()
        for t in self.tasks:
            if t.priority.lower() == p:
                print(f"{t.id}. {t.title} - Due: {t.due_date}")

    def show_stats(self):
        done = sum(1 for t in self.tasks if t.completed)
        high = sum(1 for t in self.tasks if t.priority == "High")
        print("\n--- TASK STATISTICS ---")
        print(f"Total Tasks: {len(self.tasks)}")
        print(f"Completed: {done}")
        print(f"Pending: {len(self.tasks) - done}")
        print(f"High Priority Tasks: {high}")

    def run(self):
        while True:
            print("\n--- TO-DO MENU ---")
            print("1. Add New Task\n2. View All Tasks\n"
                  "3. Mark Task as Complete\n4. Delete Task")
            print("5. Search Task\n6. Filter by Priority\n"
                  "7. View Statistics\n8. Exit")
            choice = read_int("Choice: ")
            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_all_tasks()
            elif choice == 3:
                self.mark_complete()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.search_task()
            elif choice == 6:
                self.filter_by_priority()
            elif choice == 7:
                self.show_stats()
            elif choice == 8:
                print("Saving and exiting...")
                break
            else:
                print("Invalid!")


if __name__ == "__main__":
    TodoManager().run()
