from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..deps import get_current_user
from ..models import ArtSection, Artwork, User
from ..schemas import (
    ArtSectionOut,
    ArtSectionUpdate,
    ArtTourOut,
    ArtworkCreate,
    ArtworkOut,
    ArtworkUpdate,
)

router = APIRouter(prefix="/art-tour", tags=["art-tour"])


def _next_order(db: Session, gallery: str) -> int:
    top = db.query(func.max(Artwork.sort_order)).filter(Artwork.gallery == gallery).scalar()
    return 0 if top is None else top + 1


@router.get("", response_model=ArtTourOut)
def get_art_tour(db: Session = Depends(get_db)):
    """Public — the Art Tour page loads everything it shows from this one call."""
    sections = {s.key: s for s in db.query(ArtSection).all()}
    artworks = db.query(Artwork).order_by(Artwork.gallery, Artwork.sort_order, Artwork.id).all()
    return {"sections": sections, "artworks": artworks}


@router.put("/sections/{key}", response_model=ArtSectionOut)
def update_section(
    key: str,
    payload: ArtSectionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # login required
):
    section = db.query(ArtSection).filter(ArtSection.key == key).first()
    if section is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Section not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(section, field, value)
    db.commit()
    db.refresh(section)
    return section


@router.post("/artworks", response_model=ArtworkOut, status_code=status.HTTP_201_CREATED)
def create_artwork(
    payload: ArtworkCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # login required
):
    data = payload.model_dump()
    # New artworks go to the end of their gallery unless a position is given.
    if data["sort_order"] is None:
        data["sort_order"] = _next_order(db, data["gallery"])
    artwork = Artwork(**data)
    db.add(artwork)
    db.commit()
    db.refresh(artwork)
    return artwork


@router.put("/artworks/{artwork_id}", response_model=ArtworkOut)
def update_artwork(
    artwork_id: int,
    payload: ArtworkUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # login required
):
    artwork = db.query(Artwork).filter(Artwork.id == artwork_id).first()
    if artwork is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Artwork not found")

    changes = payload.model_dump(exclude_unset=True)
    # Moving to the other gallery puts it at the end there (unless the caller
    # also says exactly where).
    if "gallery" in changes and changes["gallery"] != artwork.gallery and "sort_order" not in changes:
        changes["sort_order"] = _next_order(db, changes["gallery"])
    if changes.get("sort_order") is None:
        changes.pop("sort_order", None)

    for field, value in changes.items():
        setattr(artwork, field, value)
    db.commit()
    db.refresh(artwork)
    return artwork


@router.delete("/artworks/{artwork_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_artwork(
    artwork_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # login required
):
    artwork = db.query(Artwork).filter(Artwork.id == artwork_id).first()
    if artwork is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Artwork not found")
    db.delete(artwork)
    db.commit()
    return None
