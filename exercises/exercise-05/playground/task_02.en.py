import json
from dataclasses import dataclass
from pathlib import Path

# ==================================================
# INPUT DATA
# ==================================================

# The starter's offline fixtures are next to the program in the editor:
#   sample_users.json, sample_todos.json

FIXTURE_DIR = Path(__file__).parent

users_data = json.loads((FIXTURE_DIR / "sample_users.json").read_text(encoding="utf-8"))
todos_data = json.loads((FIXTURE_DIR / "sample_todos.json").read_text(encoding="utf-8"))

# ==================================================
# MODELS FROM THE STARTER
# ==================================================


@dataclass(frozen=True)
class User:
    id: int
    name: str
    username: str
    email: str


@dataclass(frozen=True)
class Todo:
    id: int
    user_id: int
    title: str
    completed: bool


class ApiError(Exception):
    """A readable problem that the CLI can report without a traceback."""


# ==================================================
# Task 2.1 – Parse into the models
# ==================================================


def parse_user(data: dict) -> User:
    raise NotImplementedError("Complete in task 2.")


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Complete in task 2.")


# TODO: keep only the model fields; the API field userId belongs in user_id

# ==================================================
# Task 2.2 – Invalid input
# ==================================================

# TODO: reject a missing identifier and an invalid completed type
#       with your own readable exception

missing_id = {"name": "No ID", "username": "noid", "email": "noid@example.com"}
wrong_completed = {"id": 3, "userId": 1, "title": "Wrong type", "completed": "yes"}

# ==================================================
# Task 2.3 – Check against the offline fixtures
# ==================================================

# TODO: parse users_data and todos_data and print the resulting models
