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

# Another user whose username differs from Bret only in letter case.
similar_user = {"id": 11, "name": "Bret Novak", "username": "BRET", "email": "bret.novak@example.com"}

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


# ==================================================
# Task 3.1 – Look up by username or email
# ==================================================


def find_user(users: list[User], query: str) -> User:
    raise NotImplementedError("Complete in task 3.")


# TODO: compare without regard to letter case

# ==================================================
# Task 3.2 – No match and multiple matches
# ==================================================

# TODO: no match must not end in an accidental IndexError and multiple
#       matches must be reported; try it with the fixtures and similar_user

# ==================================================
# Task 3.3 – Request separate from searching
# ==================================================

# TODO: a separate function loads users from /users and find_user() then
#       searches only the local list; look up Bret as in the expected output
