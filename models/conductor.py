from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from utils.enum import MarcaConductor

class ConductorBase(SQLModel):
    nombre: Optional[str] = Field(default=None)
    edad: Optional[int] = Field(default=0, ge=18, le=50)

class Conductor(ConductorBase, table=True):
    id: int = Field(default=None, primary_key=True)
    vehiculoID: int = Field(default=None, foreign_key="vehiculo.id")
    vehiculo: "Vehiculo" = Relationship(back_populates="conductor")

class ConductorCreate(ConductorBase):
    pass

class ConductorUpdate(ConductorBase):
    pass

class ConductorDelete(ConductorBase):
    pass


# Importaciones diferidas
from .vehiculo import Vehiculo