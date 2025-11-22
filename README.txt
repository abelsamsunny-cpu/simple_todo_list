----Simple Python To-Do List Manager----

---Project Description---

This project is a basic command-line application designed to manage a simple list of tasks. It allows users to add new items, view the current list, and mark tasks as completed.

The primary goal of this project is to demonstrate and solidify fundamental concepts in Python programming.

--🛠️ Concepts Demonstrated--

The application relies entirely on core Python features and standard library functions:

--Concept--

-Usage in Project-

-Lists-

Used globally as tasks to hold the entire collection of to-do items.

-Dictionaries-

Used to define the structure of individual tasks, allowing us to store a description (string) and a status (boolean) together.

--Functions--

Used to modularize the application logic (add_task, view_tasks, mark_task_done).

--while Loops--

Used in main_menu() to keep the application running continuously until the user explicitly chooses to quit.

--if/elif/else--

Used for managing the user's menu choice and for determining the task status display (DONE vs. PENDING).

--enumerate()--

Used within view_tasks() to display a clean, numbered list to the user.

--Basic Error Handling--

A try...except block is included to prevent crashes if a user enters non-numeric input when marking a task as done.

---🚀 How to Run the Application---

--Prerequisites--

You need to have Python installed on your system (Python 3.x is recommended).

--Steps--

1) Save the file: Save the project code as todo_list.py.

2) Open your Terminal/Command Prompt.

3) Navigate to the directory where you saved the file.

4) Execute the script using the Python interpreter:

"python todo_list.py"
