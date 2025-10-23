from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from utils.enum import Estado, Lugar

class DestinoBase(SQLModel):
    lugarDestino: Lugar = Field(default=Lugar.BOGOTA)
    placa: Optional[str] = Field(default=None)
    modelo: int = Field(default=2025, ge=2010, le=2026)
    usaGasolina: bool = Field(default=True)

class Destino(DestinoBase, table=True):
    id: int = Field(default=None, primary_key=True)
    vehiculoID: int = Field(default=None, foreign_key="vehiculo.id")
    vehiculo: "Vehiculo" = Relationship(back_populates="destinos")

class DestinoCreate(DestinoBase):
    pass

class DestinoUpdate(DestinoBase):
    pass

class DestinoDelete(DestinoBase):
    pass


# Importaciones diferidas
from .vehiculo import Vehiculo