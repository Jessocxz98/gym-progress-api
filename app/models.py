from sqlalchemy import Column, Integer, String, Float, Date
from datetime import date

from app.database import Base

class Lift(Base):
    __tablename__ = "lifts"

    id = Column(Integer, primary_key=True, index=True)
    exercise = Column(String, index=True, nullable=False)
    weight = Column(Float, nullable=False)
    reps = Column(Integer, nullable=False)
    date = Column(Date, default=date.today)
