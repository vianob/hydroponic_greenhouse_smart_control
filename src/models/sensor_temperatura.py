from .sensor import Sensor

class SensorTemperatura(Sensor):
    def __init__(self, unidad="°C"):
        self.unidad = unidad

    def leer_dato(self):
        return f"25{self.unidad}"
