from datetime import date
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(
    title="FastAPI Fundamentals: Bands Lab",
    description=(
        "A teaching project that demonstrates FastAPI endpoints, query parameters, "
        "Pydantic models (including nested models), and request/response validation."
    ),
    version="1.0.0",
)


# ------------------------------
# Pydantic Models (Schemas)
# ------------------------------
class Band(BaseModel):
    id: int = Field(..., ge=1, description="Unique identifier (>=1).")
    name: str = Field(..., min_length=1, description="Band name.")
    genre: str = Field(..., min_length=1, description="Music genre (e.g., Rock, Metal, Hip-hop).")


class Album(BaseModel):
    title: str = Field(..., min_length=1)
    release_date: date


class BandWithAlbums(BaseModel):
    id: int
    name: str
    genre: str
    albums: List[Album] = []


# ------------------------------
# In-memory 'database'
# ------------------------------
BANDS: List[Band] = [
    Band(id=1, name="The Kinks", genre="Rock"),
    Band(id=2, name="Aphex Twin", genre="Electronic"),
    Band(id=3, name="Black Sabbath", genre="Metal"),
    Band(id=4, name="Wu-Tang Clan", genre="Hip-hop"),
]

BANDS_WITH_ALBUMS: List[BandWithAlbums] = [
    BandWithAlbums(
        id=1,
        name="The Beatles",
        genre="Rock",
        albums=[
            Album(title="Abbey Road", release_date=date(1969, 9, 26)),
            Album(title="Sgt. Pepper's Lonely Hearts Club Band", release_date=date(1967, 6, 1)),
        ],
    )
]


# ------------------------------
# Routes / Endpoints
# ------------------------------
@app.get("/", tags=["root"])
async def index():
    """Health check / Welcome endpoint."""
    return {"message": "Hello, FastAPI! Welcome to the Band API."}


@app.get("/bands", response_model=List[Band], tags=["bands"])
async def get_bands():
    """Return all bands. Response is validated against the Band schema."""
    return BANDS


@app.get("/bands_by_genre", response_model=List[Band], tags=["bands"])
async def bands_by_genre(genre: str = Query(..., description="Filter by genre (case-insensitive).")):
    """Filter bands by genre via query parameter, e.g. /bands_by_genre?genre=rock"""
    result = [b for b in BANDS if b.genre.lower() == genre.lower()]
    return result


@app.get("/bands_with_albums", response_model=List[BandWithAlbums], tags=["bands"])
async def get_bands_with_albums():
    """Demonstrates nested response models (BandWithAlbums)."""
    return BANDS_WITH_ALBUMS


@app.post("/bands", response_model=Band, status_code=201, tags=["bands"])
async def add_band(band: Band):
    """Add a new Band object from the request body (validated by Pydantic)."""
    # Ensure unique id (simple in-memory check)
    if any(existing.id == band.id for existing in BANDS):
        raise HTTPException(status_code=409, detail=f"Band with id={band.id} already exists.")
    BANDS.append(band)
    return band


@app.put("/bands/{band_id}", response_model=Band, tags=["bands"])
async def update_band(band_id: int, payload: Band):
    """Replace an existing band by id."""
    for idx, existing in enumerate(BANDS):
        if existing.id == band_id:
            # Keep id consistent with path param
            updated = Band(id=band_id, name=payload.name, genre=payload.genre)
            BANDS[idx] = updated
            return updated
    raise HTTPException(status_code=404, detail=f"Band with id={band_id} not found.")


@app.delete("/bands/{band_id}", status_code=204, tags=["bands"])
async def delete_band(band_id: int):
    """Delete a band by id."""
    for idx, existing in enumerate(BANDS):
        if existing.id == band_id:
            del BANDS[idx]
            return
    raise HTTPException(status_code=404, detail=f"Band with id={band_id} not found.")


# Notes:
# - This project uses an in-memory list for simplicity. In a real app, you'd use a database.
# - response_model ensures only the fields specified in the model are returned (extra fields are filtered).
# - Using 'async def' allows FastAPI/Starlette to handle concurrent requests efficiently.
