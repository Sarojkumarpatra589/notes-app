from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.schemas.note import NoteCreate, NoteResponse
from app.crud import note as crud

router = APIRouter(prefix="/notes", tags=["Notes"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[NoteResponse])
def read_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)

@router.get("/{note_id}", response_model=NoteResponse)
def read_note(note_id: int, db: Session = Depends(get_db)):
    return crud.get_note(db, note_id)

@router.post("/", response_model=NoteResponse)
def create(note: NoteCreate, db: Session = Depends(get_db)):
    return crud.create_note(db, note)

@router.put("/{note_id}", response_model=NoteResponse)
def update(note_id: int, note: NoteCreate, db: Session = Depends(get_db)):
    return crud.update_note(db, note_id, note)

@router.delete("/{note_id}")
def delete(note_id: int, db: Session = Depends(get_db)):
    return crud.delete_note(db, note_id)