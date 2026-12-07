import json
from dataclasses import dataclass
from pathlib import Path

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Offline fixtures zo startera sú v editore vedľa programu:
#   sample_users.json, sample_todos.json

FIXTURE_DIR = Path(__file__).parent
BASE_URL = "https://jsonplaceholder.typicode.com"

users_data = json.loads((FIXTURE_DIR / "sample_users.json").read_text(encoding="utf-8"))
todos_data = json.loads((FIXTURE_DIR / "sample_todos.json").read_text(encoding="utf-8"))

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


# ==================================================
# Úloha 5.1 – Štatistika bez HTTP
# ==================================================

# TODO: funkcia dostane zoznam Todo a vráti počet hotových a otvorených úloh
#       a percento dokončenia; prázdny zoznam nesmie viesť k deleniu nulou

# ==================================================
# Úloha 5.2 – Formátovanie reportu
# ==================================================


def format_report(user: User, todos: list[Todo]) -> str:
    raise NotImplementedError("Doplňte v úlohe 5.")


# TODO: meno, username, štatistika a najviac tri názvy otvorených úloh

# ==================================================
# Úloha 5.3 – Report z dvoch endpointov
# ==================================================

# TODO: overte report najprv nad fixtures a prázdnym zoznamom, potom
#       spojte /users a /todos pre Bret podľa očakávaného výstupu
