"""The Art Tour (Tab 7) menu entry is added to an existing live database."""
from sqlalchemy import text

from app.database import engine, SessionLocal
from app.models import MenuItem
from app.migrations import ensure_menu_items


def _seed_old_menu():
    """The 6 sections a live database had before the Art Tour existed
    (with a customised order: Neighborhood Map last)."""
    db = SessionLocal()
    db.query(MenuItem).delete()
    keys = ["see", "do", "eat", "drive", "running", "map"]
    for i, k in enumerate(keys):
        db.add(MenuItem(key=k, label=k.title(), tagline="x", sort_order=i))
    db.commit()
    db.close()


def test_adds_art_tour_at_the_end_without_reordering(client):
    _seed_old_menu()
    assert ensure_menu_items(engine) == ["arttour"]

    items = client.get("/menu").json()
    assert [i["key"] for i in items] == ["see", "do", "eat", "drive", "running", "map", "arttour"]
    art = items[-1]
    assert art["label"] == "The Vagabond Club Art Tour"
    assert art["tagline"]


def test_is_idempotent_and_keeps_staff_edits(client, auth):
    _seed_old_menu()
    ensure_menu_items(engine)
    r = client.put("/menu/arttour", json={"label": "Art Tour", "tagline": "Edited"}, headers=auth)
    assert r.status_code == 200

    assert ensure_menu_items(engine) == []  # second start-up adds nothing
    items = client.get("/menu").json()
    assert len(items) == 7
    assert items[-1]["label"] == "Art Tour" and items[-1]["tagline"] == "Edited"


def test_empty_menu_is_left_for_the_seed_script(client):
    db = SessionLocal()
    db.query(MenuItem).delete()
    db.commit()
    db.close()
    assert ensure_menu_items(engine) == []
    assert client.get("/menu").json() == []


def test_seed_script_includes_art_tour_last():
    from scripts.seed_menu_items import DEFAULT_MENU

    assert DEFAULT_MENU[-1]["key"] == "arttour"
    assert [m["sort_order"] for m in DEFAULT_MENU] == list(range(len(DEFAULT_MENU)))
