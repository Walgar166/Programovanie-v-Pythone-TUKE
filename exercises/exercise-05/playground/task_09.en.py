from dataclasses import dataclass

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

TODO_ID = 1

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


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Complete in task 2.")


# ==================================================
# Task 9.1 – Prediction from the documentation
# ==================================================

# Write it down before running the requests.
#
# PATCH /todos/1, expected status:
# DELETE /todos/1, expected status:
# What a later GET /todos/1 returns:

# ==================================================
# Task 9.2 – PATCH and DELETE
# ==================================================

# Replace it with your version from task 8.
# TODO: complete_todo() changes only completed, delete_todo() deletes the resource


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
# Task 9.3 – Compare with GET
# ==================================================

# TODO: for each operation print the request body, status, response body
#       and the result of a later GET; explain the difference between
#       an HTTP success and a persistent change of data
