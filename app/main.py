from __future__ import annotations
from datetime import date
from typing import List, Union

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app.models import Lift

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gym Progress API", description="API for tracking gym progress", version="1.0.0")

class LiftCreate(BaseModel):
    exercise: str
    weight: float
    reps: int
    date: Union[date, None] = None

class LiftResponse(BaseModel):
    id: int
    exercise: str
    weight: float
    reps: int
    date: date

    class Config:
        from_attributes = True

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/lifts", response_model=LiftResponse)
def create_lift(lift: LiftCreate, db: Session = Depends(get_db)):
    new_lift = Lift(
        exercise=lift.exercise, 
        weight=lift.weight, 
        reps=lift.reps, 
        date=lift.date or date.today()
    )
    db.add(new_lift)
    db.commit()
    db.refresh(new_lift)
    return new_lift

@app.get("/lifts", response_model=List[LiftResponse])
def get_lifts(db: Session = Depends(get_db)):
    return db.query(Lift).all()

@app.get("/lifts/{exercise}", response_model=List[LiftResponse])
def get_lifts_by_exercise(exercise: str, db: Session = Depends(get_db)):
    lifts = db.query(Lift).filter(Lift.exercise == exercise).all()
    if not lifts:
        raise HTTPException(status_code=404, detail="No lifts found for this exercise")
    return lifts

@app.delete("/lifts/{lift_id}")
def delete_lift(lift_id: int, db: Session = Depends(get_db)):
    lift = db.query(Lift).filter(Lift.id == lift_id).first()
    if not lift:
        raise HTTPException(status_code=404, detail="Lift not found")
    db.delete(lift)
    db.commit()
    return {"message": "Lift deleted successfully"}