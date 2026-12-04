import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-filter-injection-tests")
os.environ["POCKETBASE_URL"] = ""

from app.infrastructure.repositories.supply_reservation_repository import SupplyReservationRepository

MALICIOUS_ID = 'x" || status != "'


class RecordingClient:
    def __init__(self) -> None:
        self.filters: list[str] = []

    def request(self, method, path, params=None, **kwargs):
        self.filters.append((params or {}).get("filter", ""))
        return {"items": [], "totalPages": 1}


def test_sum_pending_quantity_escapes_user_supplied_stock_item_id():
    client = RecordingClient()

    SupplyReservationRepository(client).sum_pending_quantity(MALICIOUS_ID)

    unescaped_quotes = client.filters[0].replace('\\"', "").count('"')
    assert unescaped_quotes == 4, client.filters[0]
