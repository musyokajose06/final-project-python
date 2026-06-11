#!/usr/bin/env python3

import argparse
import sys
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import (
    load_users, save_users, get_user_by_name, 
    load_projects, save_projects, get_project_by_title, get_project_by_id,
    load_tasks, save_tasks, 
)


# Helper functions for consistent output formatting

def success(msg):
    print(f"SUCCESS {msg}")

def error(msg):
    print(f"ERR  {msg}")
    sys.exit(1)

def info(msg):
    print(f"INFO   {msg}")

def divider():
    print("─" * 55)


# User Commands
def add_user(args):
    users = load_users()
    if any(u.name.lower() == args.name.lower() for u in users):
        error(f"User '{args.name}' already exists.")
    user = User(name=args.name, email=args.email)
    users.append(user)
    save_users(users)
    success(f"User created: {user}")


def list_users(args):
    users = load_users()
    if not users:
        info("No users found.")
        return
    divider()
    print(f"{'ID':<5} {'Name':<20} {'Email':<30} {'Projects'}")
    divider()
    for u in users:
        print(f"{u.id:<5} {u.name:<20} {u.email:<30} {len(u.project_ids)}")
    divider()


def update_user(args):
    users = load_users()
    user = next((u for u in users if u.id == args.id), None)
    if not user:
        error(f"No user with ID {args.id}.")
    if args.name:
        user.name = args.name
    if args.email:
        user.email = args.email
    save_users(users)
    success(f"User #{args.id} updated: {user}")


# Project Commands

def add_project(args):
    users = load_users()
    user = get_user_by_name(args.user)
    if not user:
        error(f"User '{args.user}' not found.")

    projects = load_projects()
    project = Project(
        title=args.title,
        description=args.description or "",
        due_date=args.due_date,
        owner_id=user.id,
    )
    projects.append(project)
    save_projects(projects)

    # Link project to user
    target = next(u for u in users if u.id == user.id)
    target.add_project(project.id)
    save_users(users)

    success(f"Project created for '{user.name}':\n{project}")


def list_projects(args):
    projects = load_projects()
    if args.user:
        user = get_user_by_name(args.user)
        if not user:
            error(f"User '{args.user}' not found.")
        projects = [p for p in projects if p.id in user.project_ids]
        if not projects:
            info(f"'{args.user}' has no projects.")
            return
        print(f"\nProjects for {user.name}:")
    elif not projects:
        info("No projects found.")
        return

    divider()
    for p in projects:
        print(p)
        divider()


def update_project(args):
    projects = load_projects()
    project = next((p for p in projects if p.id == args.id), None)
    if not project:
        error(f"No project with ID {args.id}.")
    if args.title:
        project.title = args.title
    if args.description:
        project.description = args.description
    if args.due_date:
        project.due_date = args.due_date
    save_projects(projects)
    success(f"Project #{args.id} updated:\n{project}")


def add_contributor(args):
    """Add a contributor (many-to-many) to a project."""
    project = get_project_by_id(args.project_id)
    if not project:
        error(f"No project with ID {args.project_id}.")
    user = get_user_by_name(args.user)
    if not user:
        error(f"User '{args.user}' not found.")
    projects = load_projects()
    target = next(p for p in projects if p.id == project.id)
    target.add_contributor(user.id)
    save_projects(projects)
    success(f"'{user.name}' added as contributor to project '{project.title}'.")


# Task Commands
def add_task(args):
    project = get_project_by_title(args.project)
    if not project:
        error(f"Project '{args.project}' not found.")

    tasks = load_tasks()
    task = Task(
        title=args.title,
        status="pending",
        assigned_to=args.assigned_to,
        project_id=project.id,
    )
    tasks.append(task)
    save_tasks(tasks)

    projects = load_projects()
    target = next(p for p in projects if p.id == project.id)
    target.add_task(task.id)
    save_projects(projects)

    success(f"Task added to '{project.title}':\n{task}")


def list_tasks(args):
    project = get_project_by_title(args.project)
    if not project:
        error(f"Project '{args.project}' not found.")
    tasks = load_tasks()
    project_tasks = [t for t in tasks if t.id in project.task_ids]
    if not project_tasks:
        info(f"No tasks for project '{project.title}'.")
        return
    print(f"\nTasks for '{project.title}':")
    divider()
    for t in project_tasks:
        print(t)
    divider()


def complete_task(args):
    tasks = load_tasks()
    task = next((t for t in tasks if t.id == args.id), None)
    if not task:
        error(f"No task with ID {args.id}.")
    task.complete()
    save_tasks(tasks)
    success(f"Task #{args.id} marked as complete: '{task.title}'")


def update_task(args):
    tasks = load_tasks()
    task = next((t for t in tasks if t.id == args.id), None)
    if not task:
        error(f"No task with ID {args.id}.")
    if args.title:
        task.title = args.title
    if args.status:
        task.status = args.status
    if args.assigned_to:
        task.assigned_to = args.assigned_to
    save_tasks(tasks)
    success(f"Task #{args.id} updated:\n{task}")



def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pm",
        description="CLI Project Management Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py add-user --name Alice --email alice@dev.com
  python main.py add-project --user Alice --title "Web App" --due-date 2025-12-31
  python main.py add-task --project "Web App" --title "Design homepage" --assigned-to Alice
  python main.py complete-task --id 1
  python main.py list-projects --user Alice
  python main.py list-tasks --project "Web App"
        """,
    )
    sub = parser.add_subparsers(dest="command", metavar="command")
    sub.required = True

    # ── add-user ──
    p_au = sub.add_parser("add-user", help="Create a new user")
    p_au.add_argument("--name", required=True, help="User's full name")
    p_au.add_argument("--email", required=True, help="User's email")
    p_au.set_defaults(func=add_user)

    # ── list-users ──
    p_lu = sub.add_parser("list-users", help="List all users")
    p_lu.set_defaults(func=list_users)

    # ── update-user ──
    p_uu = sub.add_parser("update-user", help="Update a user's details")
    p_uu.add_argument("--id", required=True, type=int, help="User ID")
    p_uu.add_argument("--name", help="New name")
    p_uu.add_argument("--email", help="New email")
    p_uu.set_defaults(func=update_user)

    # ── add-project ──
    p_ap = sub.add_parser("add-project", help="Add a project to a user")
    p_ap.add_argument("--user", required=True, help="Owner's name")
    p_ap.add_argument("--title", required=True, help="Project title")
    p_ap.add_argument("--description", help="Short description")
    p_ap.add_argument("--due-date", dest="due_date", help="Due date (YYYY-MM-DD)")
    p_ap.set_defaults(func=add_project)

    # ── list-projects ──
    p_lp = sub.add_parser("list-projects", help="List projects (optionally filter by user)")
    p_lp.add_argument("--user", help="Filter by user name")
    p_lp.set_defaults(func=list_projects)

    # ── update-project ──
    p_up = sub.add_parser("update-project", help="Edit a project's details")
    p_up.add_argument("--id", required=True, type=int, help="Project ID")
    p_up.add_argument("--title", help="New title")
    p_up.add_argument("--description", help="New description")
    p_up.add_argument("--due-date", dest="due_date", help="New due date")
    p_up.set_defaults(func=update_project)

    # ── add-contributor ──
    p_ac = sub.add_parser("add-contributor", help="Add a user as a project contributor")
    p_ac.add_argument("--project-id", dest="project_id", required=True, type=int)
    p_ac.add_argument("--user", required=True, help="Contributor's name")
    p_ac.set_defaults(func=add_contributor)

    # ── add-task ──
    p_at = sub.add_parser("add-task", help="Add a task to a project")
    p_at.add_argument("--project", required=True, help="Project title")
    p_at.add_argument("--title", required=True, help="Task title")
    p_at.add_argument("--assigned-to", dest="assigned_to", help="Assignee name")
    p_at.set_defaults(func=add_task)

    # ── list-tasks ──
    p_lt = sub.add_parser("list-tasks", help="List tasks for a project")
    p_lt.add_argument("--project", required=True, help="Project title")
    p_lt.set_defaults(func=list_tasks)

    # ── update-task ──
    p_ut = sub.add_parser("update-task", help="Edit a task")
    p_ut.add_argument("--id", required=True, type=int, help="Task ID")
    p_ut.add_argument("--title", help="New title")
    p_ut.add_argument("--status", choices=["pending", "in-progress", "complete"])
    p_ut.add_argument("--assigned-to", dest="assigned_to", help="Reassign to")
    p_ut.set_defaults(func=update_task)

    # ── complete-task ──
    p_ct = sub.add_parser("complete-task", help="Mark a task as complete")
    p_ct.add_argument("--id", required=True, type=int, help="Task ID")
    p_ct.set_defaults(func=complete_task)

    return parser


# Entry Point 

if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)