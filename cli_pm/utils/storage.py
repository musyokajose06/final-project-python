import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PROJECTS_FILE = os.path.join(DATA_DIR, "projects.json")
TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")


def _ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def _read_json(filepath: str) -> list:
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def _write_json(filepath: str, data: list):
    _ensure_data_dir()
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


# Users

def load_users() -> list[User]:
    return [User.from_dict(d) for d in _read_json(USERS_FILE)]


def save_users(users: list[User]):
    _write_json(USERS_FILE, [u.to_dict() for u in users])


def get_user_by_name(name: str) -> User | None:
    for u in load_users():
        if u.name.lower() == name.lower():
            return u
    return None


def get_user_by_id(user_id: int) -> User | None:
    for u in load_users():
        if u.id == user_id:
            return u
    return None


# Projects

def load_projects() -> list[Project]:
    return [Project.from_dict(d) for d in _read_json(PROJECTS_FILE)]


def save_projects(projects: list[Project]):
    _write_json(PROJECTS_FILE, [p.to_dict() for p in projects])


def get_project_by_title(title: str) -> Project | None:
    for p in load_projects():
        if p.title.lower() == title.lower():
            return p
    return None


def get_project_by_id(project_id: int) -> Project | None:
    for p in load_projects():
        if p.id == project_id:
            return p
    return None


# Tasks

def load_tasks() -> list[Task]:
    return [Task.from_dict(d) for d in _read_json(TASKS_FILE)]


def save_tasks(tasks: list[Task]):
    _write_json(TASKS_FILE, [t.to_dict() for t in tasks])


def get_task_by_id(task_id: int) -> Task | None:
    for t in load_tasks():
        if t.id == task_id:
            return t
    return None