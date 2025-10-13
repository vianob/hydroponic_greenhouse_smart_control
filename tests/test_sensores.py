from src.invernadero import Invernadero
from src.models.sensor_temperatura import SensorTemperatura
from src.models.sensor_humedad import SensorHumedad

def test_lectura_polimorfica():
    inv = Invernadero([SensorTemperatura(), SensorHumedad()])
    lecturas = inv.leer_todos()
    assert any("°C" in x for x in lecturas)
    assert any("%" in x for x in lecturas)
