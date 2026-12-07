from dataclasses import dataclass

import httpx

# ==================================================
# INPUT DATA
# ==================================================

# The editor sends real HTTP requests to a public testing API.
# Documentation: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"
USER_ID = 1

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
# Task 4.1 – Query parameter
# ==================================================

# TODO: load the tasks of USER_ID by filtering the /todos collection

# ==================================================
# Task 4.2 – Nested route
# ==================================================

# TODO: load the same tasks through the user's nested endpoint

# ==================================================
# Task 4.3 – Compare the sets of IDs
# ==================================================

# TODO: print the counts and whether the IDs match; if not, print the difference
#
# In README, one sentence: when is a query parameter clearer and when a nested route?
