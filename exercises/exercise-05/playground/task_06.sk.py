from dataclasses import dataclass

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Editor posiela skutočné HTTP requesty na verejné testovacie API.
# Dokumentácia: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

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


def parse_user(data: dict) -> User:
    raise NotImplementedError("Doplňte v úlohe 2.")


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Doplňte v úlohe 2.")


def find_user(users: list[User], query: str) -> User:
    raise NotImplementedError("Doplňte v úlohe 3.")


def format_report(user: User, todos: list[Todo]) -> str:
    raise NotImplementedError("Doplňte v úlohe 5.")


# ==================================================
# Úloha 6.1 – ApiClient
# ==================================================

# Kostra zo startera. Všetky requesty idú cez jeden self.client.
# TODO: skladanie URL a raise_for_status() iba na jednom mieste v triede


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
# Úloha 6.2 – Volajúci kód
# ==================================================

# TODO: vytvorte report pre Bret iba cez metódy ApiClient a klienta
#       nakoniec zatvorte
