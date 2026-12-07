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

The same goes for home-menu sections added in a later release (e.g. the
Art Tour): the live database already has its menu rows, so a new section
is added to it here, at the end, without touching the existing ones.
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


# Home-menu sections added after the first release. The label and tagline
# are only the starting text — staff can rename them in the admin. Only ever
# append to this list.
NEW_MENU_ITEMS = [
    {
        "key": "arttour",
        "label": "The Vagabond Club Art Tour",
        "tagline": "Discover the art inside The Vagabond Club",
    },
]


def ensure_menu_items(engine) -> list[str]:
    """Add any section from NEW_MENU_ITEMS that the menu doesn't have yet.

    New sections go at the END of the menu, so the order staff have set up
    is never disturbed. An empty menu table is left alone: that means a
    brand-new install, which is filled by scripts/seed_menu_items.py.
    """
    if "menu_items" not in set(inspect(engine).get_table_names()):
        return []
    added = []
    with engine.begin() as conn:
        rows = conn.execute(text("SELECT key, sort_order FROM menu_items")).fetchall()
        if not rows:
            return []
        existing = {r[0] for r in rows}
        next_order = max(r[1] for r in rows) + 1
        for item in NEW_MENU_ITEMS:
            if item["key"] in existing:
                continue
            conn.execute(
                text(
                    "INSERT INTO menu_items (key, label, tagline, sort_order) "
                    "VALUES (:key, :label, :tagline, :sort_order)"
                ),
                {**item, "sort_order": next_order},
            )
            added.append(item["key"])
            next_order += 1
    return added
