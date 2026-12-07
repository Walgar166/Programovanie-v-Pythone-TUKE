from dataclasses import dataclass

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Editor posiela skutočné HTTP requesty na verejné testovacie API.
# Dokumentácia: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

USER_ID = 1
TITLE = "  Prečítať API dokumentáciu  "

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


# ==================================================
# Úloha 8.1 – create_todo()
# ==================================================

# Nahraďte svojou verziou z úlohy 7.
# TODO: názov musí byť po strip() neprázdny a userId musí patriť existujúcemu
#       používateľovi; POST pošle JSON, očakáva 201 Created a vráti Todo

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
# Úloha 8.2 – Vytvorenie a následný GET
# ==================================================

# TODO: vytvorte úlohu, vypíšte vrátený Todo a GET requestom overte,
#       či resource s vráteným ID naozaj existuje

# ==================================================
# Úloha 8.3 – Zistenie o perzistencii
# ==================================================

# TODO: jasne vypíšte, či testovacie API vytvorenú úlohu uložilo
