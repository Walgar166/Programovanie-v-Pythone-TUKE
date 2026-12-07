from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/
# The starter's offline fixtures are next to the program in the editor:
#   sample_users.json, sample_todos.json

BASE_URL = "https://jsonplaceholder.typicode.com"
FIXTURE_DIR = Path(__file__).parent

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
# Task 10.1 – ApiClient
# ==================================================

# Replace it with your version from task 9.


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
# Task 10.2 – CLI commands
# ==================================================

# TODO: main() handles the report, create and complete commands, loads the
#       fixtures without a network request with --offline, reports expected
#       problems without a traceback and closes the client after use


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="task_report.py", description="Report of users and their tasks")
    subparsers = parser.add_subparsers(dest="command", required=True)

    report = subparsers.add_parser("report", help="show a user's report")
    report.add_argument("user", help="username or email")
    report.add_argument("--offline", action="store_true", help="load the local fixtures")

    create = subparsers.add_parser("create", help="create a new task")
    create.add_argument("user", help="username or email")
    create.add_argument("title", help="task title")

    complete = subparsers.add_parser("complete", help="mark a task as completed")
    complete.add_argument("todo_id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = create_parser().parse_args(argv)
    raise NotImplementedError(f"Complete the handling of the command: {args.command}")


# ==================================================
# Task 10.3 – Running the tool
# ==================================================

# There is no command line in the editor. The command
#   python task_report.py report Bret --offline
# corresponds to the call main(["report", "Bret", "--offline"]).
# TODO: try all commands from the assignment, including invalid input
#
# Locally in task_report.py use:
#   if __name__ == "__main__":
#       raise SystemExit(main())
