from dataclasses import dataclass

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Editor posiela skutočné HTTP requesty na verejné testovacie API.
# Dokumentácia: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"

MISSING_USER_ID = 9999
UNREACHABLE_URL = "https://api.example.invalid"
TINY_TIMEOUT = 0.001

# Kontrolované odpovede bez sieťového requestu: klient vytvorený
# s transport=httpx.MockTransport(handler) dostane odpoveď z funkcie.


def invalid_json_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, text="<html>Service Unavailable</html>")


def wrong_structure_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json={"users": []})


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
# Úloha 7.1 – ApiClient s ošetrením chýb
# ==================================================

# Nahraďte svojou verziou z úlohy 6.
# TODO: výnimky httpx preložte na vlastné výnimky s odlišným významom:
#       timeout, chyba spojenia alebo DNS, HTTP 404, neplatný JSON
#       a platný JSON s neočakávanou štruktúrou; bez holého except
# TODO: pre kontrolované odpovede doplňte do __init__ voliteľný parameter
#       transport a odovzdajte ho do httpx.Client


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
# Úloha 7.2 – Overenie scenárov
# ==================================================

# TODO: vyvolajte každý scenár pomocou vstupných dát vyššie a vypíšte
#       zrozumiteľnú správu podľa očakávaného výstupu
