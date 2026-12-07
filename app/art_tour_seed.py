"""Fills the Art Tour tables with the starting content, once."""
from .art_tour_defaults import DEFAULT_ARTWORKS, DEFAULT_SECTIONS
from .database import SessionLocal
from .models import ArtSection, Artwork


def seed_art_tour() -> bool:
    """Copy the starting content in if the Art Tour has never been set up.

    "Never been set up" means there are no section rows. Sections can't be
    deleted from the admin, so once they exist this does nothing — an artwork
    staff deliberately deleted is never put back, and edits are never
    overwritten. Returns True if it seeded.
    """
    db = SessionLocal()
    try:
        if db.query(ArtSection).count() > 0:
            return False
        for key, values in DEFAULT_SECTIONS.items():
            db.add(ArtSection(key=key, **values))
        for values in DEFAULT_ARTWORKS:
            db.add(Artwork(**values))
        db.commit()
        return True
    finally:
        db.close()
