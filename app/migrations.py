"""
Tiny, safe "add the missing column" step, run every time the app starts.

`Base.metadata.create_all()` creates tables that don't exist yet, but it
never adds a new column to a table that already exists — so after a
release that adds a column, the existing live database would be missing
it and every query on that table would fail until someone ran a
migration by hand. Doing it here makes deploying that kind of change
automatic.

Idempotent: a column that's already there is left alone, and existing
data is never touched.
"""
from sqlalchemy import inspect, text

# (table, column, SQL type). Only ever append to this list.
REQUIRED_COLUMNS = [
    ("places", "travel_mode", "VARCHAR"),
]


def _has_column(engine, table: str, column: str) -> bool:
    return column in {c["name"] for c in inspect(engine).get_columns(table)}


def ensure_columns(engine) -> list[str]:
    """Add any missing columns; returns a description of what it added."""
    added = []
    existing_tables = set(inspect(engine).get_table_names())
    for table, column, sql_type in REQUIRED_COLUMNS:
        if table not in existing_tables or _has_column(engine, table, column):
            continue
        try:
            with engine.begin() as conn:
                conn.execute(text(f"ALTER TABLE {table} ADD COLUMN {column} {sql_type}"))
            added.append(f"{table}.{column}")
        except Exception:
            # Another worker may have added it a moment ago; only a real
            # failure (column still missing) should stop the app starting.
            if not _has_column(engine, table, column):
                raise
    return added
