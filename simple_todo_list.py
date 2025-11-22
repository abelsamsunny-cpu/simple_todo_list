# --- Simple To-Do List Manager ---
# This project demonstrates basic Python concepts: lists, functions, loops, and user input.

# Global list to store the tasks. We use a list of dictionaries to hold both the task description and its status.
tasks = []

def add_task(description):
    """
    Adds a new task to the global 'tasks' list.
    A new task is always initialized as 'pending'.
    """
    # Using a dictionary to store multiple attributes (description and status)
    new_task = {
        "description": description,
        "done": False
    }
    tasks.append(new_task)
    print(f"\n✅ Task added: '{description}'")

def view_tasks():
    """
    Displays all tasks with their corresponding status and index number.
    """
    if not tasks:
        print("\n📝 Your to-do list is empty! Add some tasks.")
        return

    print("\n--- To-Do List ---")
    for index, task in enumerate(tasks):
        # Determine the status display based on the 'done' boolean flag
        status = "✅ DONE" if task["done"] else "⏳ PENDING"
        # Print the task number (starting from 1), status, and description
        print(f"[{index + 1}] {status} - {task['description']}")
    print("-" * 20)

def mark_task_done(task_number):
    """
    Marks a task as done based on its 1-based index number.
    """
    # Convert the 1-based user input to a 0-based list index
    index = task_number - 1

    # Basic error handling to ensure the index is valid
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print(f"\n🎉 Task '{tasks[index]['description']}' marked as done!")
    else:
        print(f"\n❌ Error: Task number {task_number} is invalid.")

def main_menu():
    """
    Main function to run the To-Do List application.
    It uses a while loop to keep the program running until the user quits.
    """
    print("--- Welcome to the Simple To-Do Manager ---")
    
    # The main application loop
    while True:
        print("\nSelect an option:")
        print("1. Add new task")
        print("2. View all tasks")
        print("3. Mark task as done")
        print("4. Quit")
        
        choice = input("Enter your choice (1-4): ")
        
        # Using conditional statements (if/elif/else) for menu logic
        if choice == '1':
            task_desc = input("Enter the task description: ")
            if task_desc.strip(): # Check if input is not empty
                add_task(task_desc)
            else:
                print("\n❌ Task description cannot be empty.")
        
        elif choice == '2':
            view_tasks()
        
        elif choice == '3':
            view_tasks() # Show tasks first to help the user choose the number
            if tasks:
                try:
                    task_num = int(input("Enter the number of the task to mark as done: "))
                    mark_task_done(task_num)
                except ValueError:
                    print("\n❌ Invalid input. Please enter a number.")
        
        elif choice == '4':
            print("\nGoodbye! Have a productive day.")
            break # Exit the while loop
        
        else:
            print("\n⚠️ Invalid choice. Please enter a number between 1 and 4.")

# Entry point of the script
if __name__ == "__main__":
    main_menu()