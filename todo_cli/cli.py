import os
from .service import TodoService
from .repository import InMemoryRepo
from .models import Status
from .errors import TaskNotFoundError

class TodoCLI:
    def __init__(self):
        # Initialize the service with the in-memory repository
        self.service = TodoService(InMemoryRepo())

    def display_menu(self):
        # Matches the exact menu structure from the video reference
        print("\n--- Todo Application ---")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("-----------------------")

    def run(self):
        print("Welcome to the Todo Application!") #
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-7): ") #

            try:
                if choice == "1":
                    title = input("Enter task title: ")
                    desc = input("Enter task description: ")
                    self.service.add_task(title, desc if desc else None)
                    print("Task added successfully.")

                elif choice == "2":
                    items = self.service.list_tasks()
                    print("\n--- All Tasks ---")
                    if not items:
                        print("No tasks found.")
                    for t in items:
                        status = "Done" if t.status == Status.completed else "Pending"
                        print(f"ID: {t.id} | {t.title} [{status}]")

                elif choice == "3":
                    tid = int(input("Enter task ID to update: "))
                    title = input("New title (blank to skip): ")
                    desc = input("New description (blank to skip): ")
                    self.service.update_task(tid, title if title else None, desc if desc else None)
                    print("Task updated.")

                elif choice == "4":
                    tid = int(input("Enter task ID to delete: "))
                    self.service.delete_task(tid)
                    print("Task deleted.")

                elif choice == "5":
                    tid = int(input("Enter task ID to mark complete: "))
                    # Force status to completed
                    self.service.update_task(tid, status=Status.completed.value)
                    print(f"Task {tid} marked as Complete.")

                elif choice == "6":
                    tid = int(input("Enter task ID to mark incomplete: "))
                    # Force status to pending
                    self.service.update_task(tid, status=Status.pending.value)
                    print(f"Task {tid} marked as Incomplete.")

                elif choice == "7":
                    print("Exiting...")
                    break
                
                else:
                    print("Invalid choice, please try again.")

            except TaskNotFoundError as e:
                print(f"Error: {e}")
            except ValueError:
                print("Error: Please enter a valid numeric ID.")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

def main():
    # This remains the entry point called by your main.py
    cli = TodoCLI()
    cli.run()