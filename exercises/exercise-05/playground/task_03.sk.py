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

# Ďalší používateľ, ktorého username sa líši od Bret iba veľkosťou písmen.
similar_user = {"id": 11, "name": "Bret Novak", "username": "BRET", "email": "bret.novak@example.com"}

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


# ==================================================
# Úloha 3.1 – Vyhľadanie podľa username alebo e-mailu
# ==================================================


def find_user(users: list[User], query: str) -> User:
    raise NotImplementedError("Doplňte v úlohe 3.")


# TODO: hľadajte bez rozlišovania veľkých a malých písmen

# ==================================================
# Úloha 3.2 – Žiadna a viac zhôd
# ==================================================

# TODO: žiadna zhoda nesmie skončiť náhodným IndexError a viac zhôd
#       musí program oznámiť; vyskúšajte to s fixtures a similar_user

# ==================================================
# Úloha 3.3 – Request oddelene od vyhľadávania
# ==================================================

# TODO: samostatná funkcia načíta používateľov z /users, find_user() potom
#       hľadá iba v lokálnom zozname; vyhľadajte Bret podľa očakávaného výstupu
