# Enumeraciones
from enum import Enum


# Marca del vehiculo
class MarcaVehiculo(Enum):
    VOLKSWAGEN = "VOLKSWAGEN"
    BYD = "BYD"
    NISSAN = "NISSAN"
    RENAULT = "RENAULT"

# Lugares de destino / origen
class Lugar(Enum):
    MEDELLIN = "MEDELLIN"
    CALI = "CALI"
    SANTA_MARTA = "SANTA_MARTA"
    BOGOTA = "BOGOTA"

# Estado del recorrido (ida o vuelta)
class Estado(Enum):
    INICIO = "INICIO"
    EN_CAMINO = "EN_CAMINO"
    EN_DESTINO = "EN_DESTINO"
    REGRESANDO = "REGRESANDO"
    FINALIZADO = "FINALIZADO"