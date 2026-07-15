from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from datetime import date
from app.database import Base

class LibroModel(Base):
    __tablename__ = "libros"
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    disponible = Column(Boolean, default=True)