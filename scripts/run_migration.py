import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def resolve_sqlite_path(database_url: str) -> Path:
    if database_url.startswith("sqlite:///"):
        raw_path = database_url.replace("sqlite:///", "", 1)
        return Path(raw_path)
    return Path("database") / "softlend.db"


def main() -> None:
    database_url = os.getenv("DATABASE_URL", "sqlite:///database/softlend.db")
    database_path = resolve_sqlite_path(database_url)
    schema_path = Path(__file__).resolve().parents[1] / "migrations" / "001_init.sql"

    database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(database_path) as connection:
        with schema_path.open("r", encoding="utf-8") as schema_file:
            connection.executescript(schema_file.read())
        connection.commit()

    print(f"Applied schema from {schema_path} to {database_path}")


if __name__ == "__main__":
    main()
