from .models.sensor_temperatura import SensorTemperatura
from .models.sensor_humedad import SensorHumedad


class Invernadero:
    def __init__(self, sensores=None):
        self.sensores = sensores or []

    def leer_todos(self):
        return [s.leer_dato() for s in self.sensores]

if __name__ == "__main__":
    inv = Invernadero([SensorTemperatura(), SensorHumedad()])
    print(inv.leer_todos())
