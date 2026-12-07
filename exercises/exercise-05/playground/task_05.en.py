import json
from dataclasses import dataclass
from pathlib import Path

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The starter's offline fixtures are next to the program in the editor:
#   sample_users.json, sample_todos.json

FIXTURE_DIR = Path(__file__).parent
BASE_URL = "https://jsonplaceholder.typicode.com"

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
# FUNCTIONS FROM PREVIOUS TASKS
# ==================================================

# Replace them with your versions from the previous tasks.


def parse_user(data: dict) -> User:
    raise NotImplementedError("Complete in task 2.")


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Complete in task 2.")


def find_user(users: list[User], query: str) -> User:
    raise NotImplementedError("Complete in task 3.")


# ==================================================
# Task 5.1 – Statistics without HTTP
# ==================================================

# TODO: the function receives a list of Todo objects and returns the completed
#       and open counts and the completion percentage; an empty list must not
#       cause division by zero

# ==================================================
# Task 5.2 – Format the report
# ==================================================


def format_report(user: User, todos: list[Todo]) -> str:
    raise NotImplementedError("Complete in task 5.")


# TODO: name, username, statistics and at most three open task titles

# ==================================================
# Task 5.3 – A report from two endpoints
# ==================================================

# TODO: check the report against the fixtures and an empty list first, then
#       combine /users and /todos for Bret as in the expected output
