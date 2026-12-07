from dataclasses import dataclass

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

MISSING_USER_ID = 9999
UNREACHABLE_URL = "https://api.example.invalid"
TINY_TIMEOUT = 0.001

# Controlled responses without a network request: a client created
# with transport=httpx.MockTransport(handler) receives the function's response.


def invalid_json_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, text="<html>Service Unavailable</html>")


def wrong_structure_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json={"users": []})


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
# Task 7.1 – ApiClient with error handling
# ==================================================

# Replace it with your version from task 6.
# TODO: translate httpx exceptions into your own exceptions with distinct meanings:
#       timeout, connection or DNS failure, HTTP 404, invalid JSON
#       and valid JSON with an unexpected structure; no bare except
# TODO: for the controlled responses add an optional transport parameter
#       to __init__ and pass it to httpx.Client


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
# Task 7.2 – Check the scenarios
# ==================================================

# TODO: trigger each scenario with the input data above and print a readable
#       message as in the expected output
