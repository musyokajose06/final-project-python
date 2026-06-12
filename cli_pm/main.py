#!/usr/bin/env python3

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import (
    load_users, save_users, get_user_by_name,
    load_projects, save_projects, get_project_by_title, get_project_by_id,
    load_tasks, save_tasks,
)

# Helpers

def success(msg): print(f"SUCCESS {msg}")
def error(msg):   print(f"ERR  {msg}")
def info(msg):    print(f"INFO   {msg}")
def divider():    print("─" * 55)

def prompt(label, required=True):
    while True:
        val = input(f"{label}: ").strip()
        if val or not required:
            return val or None
        print(f"{label} is required.")

def prompt_int(label):
    while True:
        try:
            return int(prompt(label))
        except (ValueError, TypeError):
            print("Please enter a valid number.")


# User commands

def add_user():
    users = load_users()
    name = prompt("Name")
    if any(u.name.lower() == name.lower() for u in users):
        error(f"User '{name}' already exists.")
    user = User(name=name, email=prompt("Email"))
    users.append(user)
    save_users(users)
    success(f"User created: {user}")

def list_users():
    users = load_users()
    if not users:
        return info("No users found.")
    divider()
    print(f"{'ID':<5} {'Name':<20} {'Email':<30} {'Projects'}")
    divider()
    for u in users:
        print(f"{u.id:<5} {u.name:<20} {u.email:<30} {len(u.project_ids)}")
    divider()

def update_user():
    users = load_users()
    uid = prompt_int("User ID")
    user = next((u for u in users if u.id == uid), None)
    if not user:
        error(f"No user with ID {uid}.")
    name, email = prompt("New name", False), prompt("New email", False)
    if name:
        user.name = name
    if email:
        user.email = email
    save_users(users)
    success(f"User #{uid} updated: {user}")


# Project commands

def add_project():
    users = load_users()
    user = get_user_by_name(prompt("Owner name"))
    if not user:
        raise ValueError("User not found.")
    project = Project(
        title=prompt("Project title"),
        description=prompt("Description", False) or "",
        due_date=prompt("Due date (YYYY-MM-DD)", False),
        owner_id=user.id,
    )
    projects = load_projects()
    projects.append(project)
    save_projects(projects)
    next(u for u in users if u.id == user.id).add_project(project.id)
    save_users(users)
    success(f"Project created for '{user.name}':\n{project}")

def list_projects():
    projects = load_projects()
    username = prompt("Filter by user name", False)
    if username:
        user = get_user_by_name(username)
        if not user:
            raise ValueError(f"User '{username}' not found.")
        projects = [p for p in projects if p.id in user.project_ids]
        if not projects:
            return info(f"'{username}' has no projects.")
        print(f"\nProjects for {user.name}:")
    elif not projects:
        return info("No projects found.")
    divider()
    for p in projects:
        print(p)
        divider()

def update_project():
    projects = load_projects()
    pid = prompt_int("Project ID")
    project = next((p for p in projects if p.id == pid), None)
    if not project:
        raise ValueError(f"No project with ID {pid}.")
    title, desc, due = prompt("New title", False), prompt("New description", False), prompt("New due date", False)
    if title:
        project.title = title
    if desc:
        project.description = desc
    if due:
        project.due_date = due
    save_projects(projects)
    success(f"Project #{pid} updated:\n{project}")

def add_contributor():
    project = get_project_by_id(prompt_int("Project ID"))
    if not project:
        raise ValueError("Project not found.")
    user = get_user_by_name(prompt("User name"))
    if not user:
        raise ValueError("User not found.")
    projects = load_projects()
    next(p for p in projects if p.id == project.id).add_contributor(user.id)
    save_projects(projects)
    success(f"'{user.name}' added as contributor to project '{project.title}'.")


# Task commands

def add_task():
    project = get_project_by_title(prompt("Project title"))
    if not project:
        raise ValueError("Project not found.")
    task = Task(
        title=prompt("Task title"),
        status="pending",
        assigned_to=prompt("Assigned to", False),
        project_id=project.id,
    )
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    projects = load_projects()
    next(p for p in projects if p.id == project.id).add_task(task.id)
    save_projects(projects)
    success(f"Task added to '{project.title}':\n{task}")

def list_tasks():
    project = get_project_by_title(prompt("Project title"))
    if not project:
        raise ValueError("Project not found.")
    tasks = [t for t in load_tasks() if t.id in project.task_ids]
    if not tasks:
        return info(f"No tasks for project '{project.title}'.")
    print(f"\nTasks for '{project.title}':")
    divider()
    for t in tasks:
        print(t)
    divider()

def complete_task():
    tasks = load_tasks()
    tid = prompt_int("Task ID")
    task = next((t for t in tasks if t.id == tid), None)
    if not task:
        raise ValueError(f"No task with ID {tid}.")
    task.complete()
    save_tasks(tasks)
    success(f"Task #{tid} marked as complete: '{task.title}'")

def update_task():
    tasks = load_tasks()
    tid = prompt_int("Task ID")
    task = next((t for t in tasks if t.id == tid), None)
    if not task:
        raise ValueError(f"No task with ID {tid}.")
    title    = prompt("New title", False)
    status   = prompt("Status (pending, in-progress, complete)", False)
    assignee = prompt("Reassign to", False)
    if title:
        task.title = title
    if status:
        task.status = status
    if assignee:
        task.assigned_to = assignee
    save_tasks(tasks)
    success(f"Task #{tid} updated:\n{task}")


# Menu & entry point 

MENU = [
    ("Add user",        add_user),
    ("List users",      list_users),
    ("Update user",     update_user),
    ("Add project",     add_project),
    ("List projects",   list_projects),
    ("Update project",  update_project),
    ("Add contributor", add_contributor),
    ("Add task",        add_task),
    ("List tasks",      list_tasks),
    ("Update task",     update_task),
    ("Complete task",   complete_task),
]

if __name__ == "__main__":
    while True:
        print("\nCLI Project Management Tool")
        divider()
        for i, (label, _) in enumerate(MENU, 1):
            print(f"{i}. {label}")
        print("0. Exit")
        divider()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        try:
            MENU[int(choice) - 1][1]()
        except (ValueError, IndexError):
            print("Invalid choice. Please try again.")
            continue