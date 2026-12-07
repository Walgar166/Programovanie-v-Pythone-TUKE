from dataclasses import dataclass

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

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


def format_report(user: User, todos: list[Todo]) -> str:
    raise NotImplementedError("Complete in task 5.")


# ==================================================
# Task 6.1 – ApiClient
# ==================================================

# Skeleton from the starter. All requests go through the single self.client.
# TODO: URL building and raise_for_status() in only one place in the class


class ApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: float = 5.0) -> None:
        self.client = httpx.Client(
            base_url=base_url,
            timeout=timeout,
            headers={"User-Agent": "python-course-task-report/1.0"},
        )

    def get_users(self) -> list[User]:
        raise NotImplementedError("Complete in tasks 1 to 3.")

    def get_user_todos(self, user_id: int) -> list[Todo]:
        raise NotImplementedError("Complete in tasks 4 to 6.")

    def create_todo(self, user_id: int, title: str) -> Todo:
        raise NotImplementedError("Complete in task 8.")

    def complete_todo(self, todo_id: int) -> Todo:
        raise NotImplementedError("Complete in task 9.")

    def delete_todo(self, todo_id: int) -> None:
        raise NotImplementedError("Complete in task 9.")

    def close(self) -> None:
        self.client.close()


# ==================================================
# Task 6.2 – Calling code
# ==================================================

# TODO: build the report for Bret only through ApiClient methods and close
#       the client at the end
