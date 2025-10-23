from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from utils.enum import MarcaVehiculo

class VehiculoBase(SQLModel):
    marca: MarcaVehiculo = Field(default=MarcaVehiculo.RENAULT)
    placa: Optional[str] = Field(default=None)
    modelo: int = Field(default=2025, ge=2010, le=2026)
    usaGasolina: bool = Field(default=True)

class Vehiculo(VehiculoBase, table=True):
    id: int = Field(default=None, primary_key=True)
    conductorID: int = Field(default=None, foreign_key="conductor.id")
    conductor: "Conductor" = Relationship(back_populates="vehiculo")
    destinoID: int = Field(default=None, foreign_key="destino.id")
    destinos: list["Destino"] = Relationship(back_populates="vehiculo")

class VehiculoCreate(VehiculoBase):
    pass

class VehiculoUpdate(VehiculoBase):
    pass

class VehiculoDelete(VehiculoBase):
    pass


# Importaciones diferidas
from .conductor import Conductor
from .destino import Destino