import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-filter-injection-tests")
os.environ["POCKETBASE_URL"] = ""

from app.infrastructure.repositories.stock_movement_repository import StockMovementRepository

MALICIOUS_ID = 'x" || stock_item_id != "'


class RecordingClient:
    def __init__(self) -> None:
        self.filters: list[str] = []

    def request(self, method, path, params=None, **kwargs):
        self.filters.append((params or {}).get("filter", ""))
        return {"items": [], "totalPages": 1}


def _is_escaped(filter_text: str) -> bool:
    return filter_text.replace('\\"', "").count('"') == 2


def test_list_recent_escapes_user_supplied_stock_item_id():
    client = RecordingClient()

    StockMovementRepository(client).list_recent(limit=5, stock_item_id=MALICIOUS_ID)

    assert _is_escaped(client.filters[0]), client.filters[0]


def test_list_all_for_item_escapes_user_supplied_stock_item_id():
    client = RecordingClient()

    StockMovementRepository(client).list_all_for_item(MALICIOUS_ID)

    assert _is_escaped(client.filters[0]), client.filters[0]
