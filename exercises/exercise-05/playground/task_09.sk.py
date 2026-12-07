from dataclasses import dataclass

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Editor posiela skutočné HTTP requesty na verejné testovacie API.
# Dokumentácia: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

TODO_ID = 1

# ==================================================
# MODELY ZO STARTERA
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
# FUNKCIE Z PREDCHÁDZAJÚCICH ÚLOH
# ==================================================

# Nahraďte ich svojimi verziami z predchádzajúcich úloh.


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Doplňte v úlohe 2.")


# ==================================================
# Úloha 9.1 – Predpoveď podľa dokumentácie
# ==================================================

# Zapíšte pred spustením requestov.
#
# PATCH /todos/1, očakávaný status:
# DELETE /todos/1, očakávaný status:
# Čo vráti následný GET /todos/1:

# ==================================================
# Úloha 9.2 – PATCH a DELETE
# ==================================================

# Nahraďte svojou verziou z úlohy 8.
# TODO: complete_todo() mení iba completed, delete_todo() zmaže resource


class ApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: float = 5.0) -> None:
        self.client = httpx.Client(
            base_url=base_url,
            timeout=timeout,
            headers={"User-Agent": "python-course-task-report/1.0"},
        )

    def get_users(self) -> list[User]:
        raise NotImplementedError("Doplňte v úlohách 1 až 3.")

    def get_user_todos(self, user_id: int) -> list[Todo]:
        raise NotImplementedError("Doplňte v úlohách 4 až 6.")

    def create_todo(self, user_id: int, title: str) -> Todo:
        raise NotImplementedError("Doplňte v úlohe 8.")

    def complete_todo(self, todo_id: int) -> Todo:
        raise NotImplementedError("Doplňte v úlohe 9.")

    def delete_todo(self, todo_id: int) -> None:
        raise NotImplementedError("Doplňte v úlohe 9.")

    def close(self) -> None:
        self.client.close()


# ==================================================
# Úloha 9.3 – Porovnanie s GET
# ==================================================

# TODO: pri každej operácii vypíšte request body, status, response body
#       a výsledok následného GET; vysvetlite rozdiel medzi úspešnou
#       HTTP odpoveďou a trvalou zmenou dát
