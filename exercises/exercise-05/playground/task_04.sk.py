from dataclasses import dataclass

import httpx

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

# Editor posiela skutočné HTTP requesty na verejné testovacie API.
# Dokumentácia: https://jsonplaceholder.typicode.com/guide/

BASE_URL = "https://jsonplaceholder.typicode.com"
USER_ID = 1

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
# Úloha 4.1 – Query parameter
# ==================================================

# TODO: načítajte úlohy používateľa USER_ID filtrovaním kolekcie /todos

# ==================================================
# Úloha 4.2 – Nested route
# ==================================================

# TODO: načítajte tie isté úlohy cez vnorený endpoint používateľa

# ==================================================
# Úloha 4.3 – Porovnanie množín ID
# ==================================================

# TODO: vypíšte počty a či sú ID rovnaké; ak sa líšia, vypíšte rozdiel
#
# Do README jednou vetou: kedy je čitateľnejší query parameter a kedy nested route?
