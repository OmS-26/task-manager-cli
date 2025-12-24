# Task Manager (CLI)

A simple command-line task management application written in Python.
This project demonstrates core programming concepts such as control flow,
data modeling, and state management in a Linux CLI environment.

## Features

- View all tasks
- Add new tasks
- Mark tasks as completed
- Delete individual tasks by ID
- Delete all tasks with confirmation
- Simple numeric task IDs (1, 2, 3, ...)
- Clean and modular code structure

## Technologies Used

- Python 3
- Linux command-line interface
- JSON (for internal data handling)

## Project Structure

task-manager-cli/

├── main.py

│ └── CLI interface and user interaction

├── task_manager.py

│ └── Task management logic

├── task.py

│ └── Task data model

├── data/

│ └── .gitkeep (keeps data directory in version control)

├── .gitignore

└── README.md 


## How to Run

1. Make sure Python 3 is installed:
python3 --version

2. Run the program from the project root:
python3 main.py

## Example Usage
1. Task Manager
2. View Tasks
3. Add Task
4. Complete Task
5. Delete Task
6. Exit
7. Delete All Tasks

## Notes

- Task data is not committed to the repository.
- Task data is local to each run environment.
- This project is intended as a learning exercise.

## Status

Complete.