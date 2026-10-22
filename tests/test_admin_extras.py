import sqlite3

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.migrations import ensure_columns
from app.models import Place


# ------------------------------------------------ top bar names + footer note --

def test_site_text_defaults_match_what_is_live_today(client):
    s = client.get("/settings").json()
    assert s["topbar_left"] == "The Serangoon House"
    assert s["topbar_right"] == "The Vagabond Club"
    assert s["footer_note"] == (
        "All information is subject to change \u2014 please contact each venue "
        "directly to confirm details before visiting."
    )


def test_site_text_is_editable_and_public(client, auth):
    r = client.put("/settings", json={"topbar_left": "  Hotel One ", "topbar_right": "Hotel Two",
                                      "footer_note": "New note"}, headers=auth)
    assert r.status_code == 200
    s = client.get("/settings").json()          # public read, no login
    assert (s["topbar_left"], s["topbar_right"], s["footer_note"]) == ("Hotel One", "Hotel Two", "New note")


def test_site_text_requires_login(client):
    assert client.put("/settings", json={"footer_note": "x"}).status_code == 401


def test_site_text_can_be_blanked_to_hide_it(client, auth):
    r = client.put("/settings", json={"footer_note": "", "topbar_right": "   "}, headers=auth)
    assert r.status_code == 200
    s = client.get("/settings").json()
    assert s["footer_note"] == "" and s["topbar_right"] == ""     # stored as blank, NOT silently reset to the default
    assert s["topbar_left"] == "The Serangoon House"              # untouched


def test_home_title_and_intro_still_cannot_be_blank(client, auth):
    assert client.put("/settings", json={"home_title": " "}, headers=auth).status_code == 422
    assert client.put("/settings", json={"home_intro": ""}, headers=auth).status_code == 422


# -------------------------------------------- address label + travel mode ------

@pytest.fixture()
def place_id(client, auth):
    r = client.post("/places", json={"category": "do", "name": "Test place", "lat": 1.3, "lng": 103.85}, headers=auth)
    assert r.status_code == 201
    return r.json()["id"]


def test_new_place_has_no_label_and_automatic_mode(client, place_id):
    p = client.get(f"/places/{place_id}").json()
    assert p["address_label"] is None and p["travel_mode"] is None


def test_address_label_can_be_set_changed_and_cleared_for_any_place(client, auth, place_id):
    put = lambda body: client.put(f"/places/{place_id}", json=body, headers=auth).json()
    assert put({"address_label": "Meeting Point"})["address_label"] == "Meeting Point"
    assert put({"address_label": "Entrance"})["address_label"] == "Entrance"
    assert put({"address_label": None})["address_label"] is None


@pytest.mark.parametrize("mode", ["walking", "driving"])
def test_travel_mode_accepts_walking_and_driving(client, auth, place_id, mode):
    r = client.put(f"/places/{place_id}", json={"travel_mode": mode}, headers=auth)
    assert r.status_code == 200 and r.json()["travel_mode"] == mode
    assert client.get(f"/places/{place_id}").json()["travel_mode"] == mode   # persisted


def test_travel_mode_rejects_anything_else(client, auth, place_id):
    for bad in ["cycling", "transit", "WALKING", ""]:
        assert client.put(f"/places/{place_id}", json={"travel_mode": bad}, headers=auth).status_code == 422
    assert client.get(f"/places/{place_id}").json()["travel_mode"] is None   # nothing changed


def test_travel_mode_back_to_automatic(client, auth, place_id):
    client.put(f"/places/{place_id}", json={"travel_mode": "driving"}, headers=auth)
    r = client.put(f"/places/{place_id}", json={"travel_mode": None}, headers=auth)
    assert r.json()["travel_mode"] is None


def test_editing_something_else_does_not_reset_the_mode(client, auth, place_id):
    client.put(f"/places/{place_id}", json={"travel_mode": "driving"}, headers=auth)
    r = client.put(f"/places/{place_id}", json={"blurb": "changed"}, headers=auth).json()
    assert r["blurb"] == "changed" and r["travel_mode"] == "driving"


def test_travel_mode_can_be_chosen_when_creating_a_place(client, auth):
    r = client.post("/places", json={"category": "see", "name": "X", "travel_mode": "driving",
                                     "address_label": "Pick-up point"}, headers=auth)
    assert r.status_code == 201
    assert r.json()["travel_mode"] == "driving" and r.json()["address_label"] == "Pick-up point"


def test_changing_a_place_requires_login(client, place_id):
    assert client.put(f"/places/{place_id}", json={"travel_mode": "driving"}).status_code == 401


# --------------------------- deploying onto the EXISTING live database ---------

def make_old_database(path):
    """A `places` table exactly as it is on the live server today: no travel_mode."""
    c = sqlite3.connect(path)
    c.execute("""CREATE TABLE places (id TEXT PRIMARY KEY, category TEXT NOT NULL, n TEXT, name TEXT NOT NULL,
                 blurb TEXT, address TEXT, address_label TEXT, hours TEXT, phone TEXT, website TEXT, walk_time INTEGER,
                 image TEXT, lat REAL, lng REAL, map_url TEXT, sort_order INTEGER, created_at TEXT, updated_at TEXT)""")
    c.execute("INSERT INTO places (id, category, n, name, address_label, sort_order) VALUES "
              "('do-10', 'do', '10', 'Explore Little India with Culture Curious', 'Meeting Point', 9)")
    c.execute("INSERT INTO places (id, category, n, name, sort_order) VALUES ('drive-1', 'drive', '1', 'Cultivate', 0)")
    c.commit(); c.close()


def test_startup_adds_the_new_column_without_touching_existing_data(tmp_path):
    db = str(tmp_path / "live.db")
    make_old_database(db)
    engine = create_engine(f"sqlite:///{db}")

    # without the startup step, the new model cannot read the old table at all
    Session = sessionmaker(bind=engine)
    with pytest.raises(Exception):
        Session().query(Place).all()

    assert ensure_columns(engine) == ["places.travel_mode"]

    rows = {p.id: p for p in Session().query(Place).all()}
    assert set(rows) == {"do-10", "drive-1"}                          # nothing lost
    assert rows["do-10"].address_label == "Meeting Point"             # existing values intact
    assert rows["do-10"].travel_mode is None and rows["drive-1"].travel_mode is None   # => automatic, same behaviour as today


def test_startup_step_is_safe_to_run_every_time(tmp_path):
    db = str(tmp_path / "live.db")
    make_old_database(db)
    engine = create_engine(f"sqlite:///{db}")
    assert ensure_columns(engine) == ["places.travel_mode"]
    assert ensure_columns(engine) == []          # second start: nothing to do, no error
    assert ensure_columns(engine) == []


def test_startup_step_ignores_a_database_with_no_places_table_yet(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'empty.db'}")
    assert ensure_columns(engine) == []          # a brand-new install creates the table via create_all instead
