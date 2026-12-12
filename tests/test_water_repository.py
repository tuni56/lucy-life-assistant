
import pytest

from lucy.memory.database import Database
from lucy.memory.water_repository import WaterRepository


@pytest.fixture
def repository(tmp_path):
    database = Database(tmp_path / "test_lucy.db")
    database.initialize()
    return WaterRepository(database)


def test_log_water_persists_record(repository):
    record = repository.log_water("user-1", 250)

    assert record["user_id"] == "user-1"
    assert record["amount_ml"] == 250
    assert record["id"] is not None
    assert record["logged_at"] is not None


def test_daily_total_accumulates_records(repository):
    today = repository.log_water("user-1", 250)["logged_at"][:10]

    repository.log_water("user-1", 500)
    repository.log_water("user-1", 250)

    total = repository.get_daily_total("user-1", today)

    assert total == 1000


def test_daily_total_is_zero_without_records(repository):
    total = repository.get_daily_total("user-1", "2026-12-12")

    assert total == 0


@pytest.mark.parametrize("amount", [0, -100])
def test_log_water_rejects_invalid_amount(repository, amount):
    with pytest.raises(ValueError, match="greater than zero"):
        repository.log_water("user-1", amount)
