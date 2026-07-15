from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from datetime import date
from app.database import Base

class EstudianteModel(Base):
    __tablename__ = "estudiantes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    carrera = Column(String, nullable=False)