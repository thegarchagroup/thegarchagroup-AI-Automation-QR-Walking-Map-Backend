"""Art Tour editing: public read, login-only writes, seeding, ordering."""
import pytest

from app.art_tour_seed import seed_art_tour
from app.database import SessionLocal
from app.models import ArtSection, Artwork


@pytest.fixture()
def tour(client):
    assert seed_art_tour() is True
    return client


def gallery(client, name):
    items = client.get("/art-tour").json()["artworks"]
    return [a for a in items if a["gallery"] == name]


def test_seed_matches_the_instructions_document(tour):
    body = tour.get("/art-tour").json()
    assert set(body["sections"]) == {"designer", "curator"}
    assert body["sections"]["designer"]["title"] == "Jacques Garcia"
    assert body["sections"]["curator"]["title"] == "Art curated by Peter Millard"
    sig, cur = gallery(tour, "signature"), gallery(tour, "curated")
    assert (len(sig), len(cur)) == (10, 33)
    assert sig[0]["title"] == "Plaza de Mayo" and sig[-1]["title"] == "Gauri Gill"
    assert cur[0]["title"] == "Savoir-Faire" and cur[-1]["title"] == "Drawing Hands"
    assert [a["sort_order"] for a in sig] == list(range(10))
    assert all(a["image"] and a["thumb"] for a in sig + cur)
    # the elephants entry keeps its second picture, paragraphs are blank-line separated
    eleph = next(a for a in sig if a["title"].startswith("The Elephants"))
    assert eleph["extra_image"]
    assert "\n\n" in eleph["body"]


def test_public_can_read_but_writes_need_login(tour):
    assert tour.get("/art-tour").status_code == 200
    assert tour.put("/art-tour/sections/designer", json={"title": "x"}).status_code == 401
    assert tour.post("/art-tour/artworks", json={"gallery": "signature", "title": "t", "image": "i"}).status_code == 401
    a_id = gallery(tour, "signature")[0]["id"]
    assert tour.put(f"/art-tour/artworks/{a_id}", json={"title": "x"}).status_code == 401
    assert tour.delete(f"/art-tour/artworks/{a_id}").status_code == 401
    assert gallery(tour, "signature")[0]["title"] == "Plaza de Mayo"  # nothing changed


def test_seed_runs_once_and_never_undoes_edits_or_deletions(tour, auth):
    first = gallery(tour, "signature")[0]
    tour.put(f"/art-tour/artworks/{first['id']}", json={"title": "Renamed"}, headers=auth)
    tour.delete(f"/art-tour/artworks/{gallery(tour, 'curated')[0]['id']}", headers=auth)
    tour.put("/art-tour/sections/designer", json={"title": "J. Garcia"}, headers=auth)

    assert seed_art_tour() is False  # a restart
    body = tour.get("/art-tour").json()
    assert body["sections"]["designer"]["title"] == "J. Garcia"
    assert gallery(tour, "signature")[0]["title"] == "Renamed"
    assert len(body["artworks"]) == 42


def test_edit_sections(tour, auth):
    r = tour.put(
        "/art-tour/sections/designer",
        json={"label": "The architect", "title": "  New name ", "body": "One.\n\nTwo.", "image": "https://x/y.jpg"},
        headers=auth,
    )
    assert r.status_code == 200
    got = tour.get("/art-tour").json()["sections"]["designer"]
    assert got == {"key": "designer", "label": "The architect", "title": "New name", "body": "One.\n\nTwo.", "image": "https://x/y.jpg"}
    # partial update leaves the rest alone
    tour.put("/art-tour/sections/curator", json={"body": "Just this."}, headers=auth)
    cur = tour.get("/art-tour").json()["sections"]["curator"]
    assert cur["body"] == "Just this." and cur["title"] == "Art curated by Peter Millard"
    # blank title refused, unknown section 404
    assert tour.put("/art-tour/sections/designer", json={"title": "   "}, headers=auth).status_code == 422
    assert tour.put("/art-tour/sections/nope", json={"title": "x"}, headers=auth).status_code == 404


def test_add_artwork_goes_to_end_of_its_gallery(tour, auth):
    r = tour.post(
        "/art-tour/artworks",
        json={"gallery": "curated", "title": " New piece ", "byline": "Someone", "body": "Text.", "image": "https://h/u.jpg", "thumb": "https://h/t.jpg"},
        headers=auth,
    )
    assert r.status_code == 201
    new = r.json()
    assert new["title"] == "New piece" and new["sort_order"] == 33 and new["gallery"] == "curated"
    cur = gallery(tour, "curated")
    assert cur[-1]["id"] == new["id"] and len(cur) == 34
    assert len(gallery(tour, "signature")) == 10
    # into an empty-ish other gallery position too
    r2 = tour.post("/art-tour/artworks", json={"gallery": "signature", "title": "S", "image": "i"}, headers=auth)
    assert r2.json()["sort_order"] == 10


@pytest.mark.parametrize(
    "payload",
    [
        {"gallery": "nope", "title": "t", "image": "i"},
        {"gallery": "signature", "title": "   ", "image": "i"},
        {"gallery": "signature", "title": "t", "image": ""},
        {"gallery": "signature", "title": "t"},
    ],
)
def test_add_artwork_validation(tour, auth, payload):
    assert tour.post("/art-tour/artworks", json=payload, headers=auth).status_code == 422


def test_edit_artwork_partial_and_clearing(tour, auth):
    a = gallery(tour, "signature")[0]
    r = tour.put(
        f"/art-tour/artworks/{a['id']}",
        json={"title": "Plaza (edited)", "byline": "", "image": "https://h/new.jpg", "thumb": "https://h/new-t.jpg"},
        headers=auth,
    )
    assert r.status_code == 200
    got = r.json()
    assert got["title"] == "Plaza (edited)" and got["byline"] is None
    assert got["image"] == "https://h/new.jpg" and got["body"] == a["body"]
    assert tour.put(f"/art-tour/artworks/{a['id']}", json={"title": ""}, headers=auth).status_code == 422
    assert tour.put("/art-tour/artworks/99999", json={"title": "x"}, headers=auth).status_code == 404
    # clearing the thumbnail / second picture
    r = tour.put(f"/art-tour/artworks/{a['id']}", json={"thumb": None, "extra_image": ""}, headers=auth)
    assert r.json()["thumb"] is None and r.json()["extra_image"] is None


def test_move_between_galleries_goes_to_the_end(tour, auth):
    a = gallery(tour, "signature")[2]
    r = tour.put(f"/art-tour/artworks/{a['id']}", json={"gallery": "curated"}, headers=auth)
    assert r.json()["gallery"] == "curated" and r.json()["sort_order"] == 33
    assert len(gallery(tour, "signature")) == 9 and len(gallery(tour, "curated")) == 34
    assert gallery(tour, "curated")[-1]["id"] == a["id"]


def test_reorder_by_swapping_sort_order(tour, auth):
    s = gallery(tour, "signature")
    a, b = s[0], s[1]
    tour.put(f"/art-tour/artworks/{a['id']}", json={"sort_order": b["sort_order"]}, headers=auth)
    tour.put(f"/art-tour/artworks/{b['id']}", json={"sort_order": a["sort_order"]}, headers=auth)
    titles = [x["title"] for x in gallery(tour, "signature")]
    assert titles[:2] == [b["title"], a["title"]]


def test_delete_artwork(tour, auth):
    a = gallery(tour, "signature")[0]
    assert tour.delete(f"/art-tour/artworks/{a['id']}", headers=auth).status_code == 204
    assert tour.delete(f"/art-tour/artworks/{a['id']}", headers=auth).status_code == 404
    assert len(gallery(tour, "signature")) == 9


def test_empty_database_returns_an_empty_tour_not_an_error(client):
    r = client.get("/art-tour")
    assert r.status_code == 200 and r.json() == {"sections": {}, "artworks": []}


def test_deleting_every_artwork_is_not_undone_by_a_restart(tour, auth):
    for a in tour.get("/art-tour").json()["artworks"]:
        tour.delete(f"/art-tour/artworks/{a['id']}", headers=auth)
    assert seed_art_tour() is False
    assert tour.get("/art-tour").json()["artworks"] == []
