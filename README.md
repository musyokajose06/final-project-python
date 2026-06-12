# This is a Project Management system with CLI interface.
## Features
- Create, read, update, and delete projects and tasks.
- Display and search projects and tasks.
- Save and load data from a file.
- File IO operations for data persistence.
- Command-line interface for user interaction.

## Usage
1. Run the script `main.py` to start the CLI.

## How the code works
- The code is organized into functions for each command (e.g., `add_user`, `add_project`, `add_task`).
- Each function interacts with the user through prompts and updates the data accordingly.
- Data is stored in JSON files for persistence, and helper functions are used to load and save this data.
- The main menu is displayed in a loop, allowing the user to choose commands until they decide to exit.
- The code uses a simple command structure, where each command corresponds to a specific function that performs the desired operation.

## Menu
1. Add user
2. Update user
3. Delete user
4. Add project
5. Update project
6. Delete project
7. Add task
8. Update task
9. Delete task