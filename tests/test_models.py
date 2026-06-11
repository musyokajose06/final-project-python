import subprocess
import sys
import unittest

from cli_pm.models.project import Project
from cli_pm.models.task import Task
from cli_pm.models.user import User


class UserModelTests(unittest.TestCase):
    def test_user_constructor_validates_name_and_email(self):
        with self.assertRaises(ValueError):
            User("", "alice@example.com")

        with self.assertRaises(ValueError):
            User("Alice", "aliceexample.com")

    def test_user_round_trip(self):
        user = User("Alice", "alice@example.com")
        data = user.to_dict()
        restored = User.from_dict(data)

        self.assertEqual(restored.name, "Alice")
        self.assertEqual(restored.email, "alice@example.com")
        self.assertEqual(restored.id, user.id)


class ProjectModelTests(unittest.TestCase):
    def test_project_constructor_validates_title(self):
        with self.assertRaises(ValueError):
            Project("")

    def test_project_round_trip(self):
        project = Project("Web App", "Build the frontend", "2025-12-31", owner_id=7)
        data = project.to_dict()
        restored = Project.from_dict(data)

        self.assertEqual(restored.title, "Web App")
        self.assertEqual(restored.description, "Build the frontend")
        self.assertEqual(restored.due_date, "2025-12-31")
        self.assertEqual(restored.owner_id, 7)
        self.assertEqual(restored.id, project.id)


class TaskModelTests(unittest.TestCase):
    def test_task_constructor_validates_title_and_status(self):
        with self.assertRaises(ValueError):
            Task("", status="pending")

        with self.assertRaises(ValueError):
            Task("Design schema", status="done")

    def test_task_round_trip(self):
        task = Task("Design schema", status="in-progress", assigned_to="Alice", project_id=3)
        data = task.to_dict()
        restored = Task.from_dict(data)

        self.assertEqual(restored.title, "Design schema")
        self.assertEqual(restored.status, "in-progress")
        self.assertEqual(restored.assigned_to, "Alice")
        self.assertEqual(restored.project_id, 3)
        self.assertEqual(restored.id, task.id)


class CliStartupTests(unittest.TestCase):
    def test_help_command_starts(self):
        result = subprocess.run(
            [sys.executable, "cli_pm/main.py", "--help"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("CLI Project Management Tool", result.stdout)


if __name__ == "__main__":
    unittest.main()