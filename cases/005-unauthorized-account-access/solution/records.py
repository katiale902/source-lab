"""Synthetic account isolation exercise. No network, real accounts or credentials."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Principal:
    account_id: str

# The test harness supplies an already authenticated principal.
# These values are fixtures, not an authentication implementation.
_RECORDS = {
    "r1": {"owner": "reader-a", "title": "The Quiet Hours"},
    "r2": {"owner": "reader-b", "title": "Paper Moons"},
}

def read_record(principal: Principal | None, record_id: str) -> tuple[int, dict]:
    if principal is None:
        return 401, {"error": "Authentication required"}
    record = _RECORDS.get(record_id)
    if record is None or record["owner"] != principal.account_id:
        return 404, {"error": "Not found"}
    return 200, {"id": record_id, "title": record["title"]}
