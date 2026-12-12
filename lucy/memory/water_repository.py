
from datetime import UTC, datetime

from lucy.memory.database import Database


class WaterRepository:
    """Handles water consumption records in SQLite."""

    def __init__(self, database: Database) -> None:
        self.database = database

    def log_water(self, user_id: str, amount_ml: int) -> dict:
        """Persist a water consumption event."""
        if amount_ml <= 0:
            raise ValueError("Water amount must be greater than zero.")

        logged_at = datetime.now(UTC).isoformat()

        with self.database.connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO water_logs (user_id, amount_ml, logged_at)
                VALUES (?, ?, ?)
                """,
                (user_id, amount_ml, logged_at),
            )

            record_id = cursor.lastrowid

        return {
            "id": record_id,
            "user_id": user_id,
            "amount_ml": amount_ml,
            "logged_at": logged_at,
        }

    def get_daily_total(self, user_id: str, date: str) -> int:
        """Return the total water consumed by a user on a UTC date."""
        with self.database.connect() as connection:
            result = connection.execute(
                """
                SELECT COALESCE(SUM(amount_ml), 0)
                FROM water_logs
                WHERE user_id = ?
                  AND date(logged_at) = ?
                """,
                (user_id, date),
            ).fetchone()

        return result[0]
