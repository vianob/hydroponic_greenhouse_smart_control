from .sensor import Sensor

class SensorHumedad(Sensor):
    def leer_dato(self):
        return "60% HR"
