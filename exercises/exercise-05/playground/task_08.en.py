from dataclasses import dataclass

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

USER_ID = 1
TITLE = "  Read the API documentation  "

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


# ==================================================
# Task 8.1 – create_todo()
# ==================================================

# Replace it with your version from task 7.
# TODO: the title must not be empty after strip() and userId must belong to an
#       existing user; POST sends JSON, expects 201 Created and returns a Todo

payload = {
    "userId": USER_ID,
    "title": TITLE,
    "completed": False,
}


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
# Task 8.2 – Create and a later GET
# ==================================================

# TODO: create the task, print the returned Todo and use a GET request to check
#       whether the resource with the returned ID really exists

# ==================================================
# Task 8.3 – Finding about persistence
# ==================================================

# TODO: state clearly whether the testing API stored the created task
