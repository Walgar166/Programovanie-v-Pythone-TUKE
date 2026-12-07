import json
from dataclasses import dataclass
from pathlib import Path

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Offline fixtures zo startera sú v editore vedľa programu:
#   sample_users.json, sample_todos.json

FIXTURE_DIR = Path(__file__).parent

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
# Úloha 2.1 – Parsovanie do modelov
# ==================================================


def parse_user(data: dict) -> User:
    raise NotImplementedError("Doplňte v úlohe 2.")


def parse_todo(data: dict) -> Todo:
    raise NotImplementedError("Doplňte v úlohe 2.")


# TODO: preberte iba polia modelu; pole userId z API patrí do user_id

# ==================================================
# Úloha 2.2 – Chybné vstupy
# ==================================================

# TODO: chýbajúci identifikátor a nesprávny typ completed odmietnite
#       vlastnou zrozumiteľnou výnimkou

missing_id = {"name": "Bez ID", "username": "noid", "email": "noid@example.com"}
wrong_completed = {"id": 3, "userId": 1, "title": "Zlý typ", "completed": "yes"}

# ==================================================
# Úloha 2.3 – Overenie nad offline fixtures
# ==================================================

# TODO: sparsujte users_data a todos_data a vypíšte výsledné modely
