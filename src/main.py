from random import uniform

class Sensor:
    def __init__(self, tipo, unidad, valor_inicial, minimo, maximo,
                 alerta_baja=None, alerta_alta=None):
        self.tipo = tipo
        self.unidad = unidad
        self.valor = valor_inicial
        self.minimo = minimo
        self.maximo = maximo
        self.alerta_baja = alerta_baja
        self.alerta_alta = alerta_alta

    def __str__(self):
        # Representación amigable para mostrar al usuario
        return f"{self.tipo.capitalize()}: {self.valor}{self.unidad}"

    def __repr__(self):
        # Representación técnica para debugging o logs
        return (f"Sensor(tipo='{self.tipo}', unidad='{self.unidad}', "
                f"valor={self.valor}, rango=({self.minimo}-{self.maximo}), "
                f"alertas=({self.alerta_baja}-{self.alerta_alta}))")
    
    def leer_valor(self):
        print(f"{self.tipo.capitalize()} actual: {self.valor}{self.unidad}")

    def lectura_automatica(self):
        variacion = uniform(-1, 1)
        nuevo_valor = round(self.valor + variacion, 2)

        if self.alerta_baja is not None and nuevo_valor < self.alerta_baja:
            print(f"⚠️ ¡Alerta! {self.tipo.capitalize()} baja: {nuevo_valor}{self.unidad}")
        elif self.alerta_alta is not None and nuevo_valor > self.alerta_alta:
            print(f"⚠️ ¡Alerta! {self.tipo.capitalize()} alta: {nuevo_valor}{self.unidad}")

        if nuevo_valor < self.minimo:
            nuevo_valor = self.minimo
        elif nuevo_valor > self.maximo:
            nuevo_valor = self.maximo

        self.valor = nuevo_valor
        print(f"Lectura automatica - {self.tipo}: {self.valor}{self.unidad}")


class Invernadero:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sensores = []

    def agregar_sensor(self, sensor):
        self.sensores.append(sensor)

    def leer_todos(self):
        print(f'Invernadero {self.nombre}')
        for sensor in self.sensores:
            sensor.leer_valor()

    def lecturas_automaticas(self, n=1):
        print(f'Invernadero: {self.nombre}')
        for ronda in range(1, n+1):
            print(f'--- Ronda {ronda} ---')
            for sensor in self.sensores:
                sensor.lectura_automatica()


if __name__ == "__main__":
    sensor_temp = Sensor('temperatura', '°C', 18, 10, 25, alerta_baja=15, alerta_alta=21)
    sensor_hum  = Sensor('humedad', '%', 61, 50, 90, alerta_baja=60, alerta_alta=70)

    inv = Invernadero('hidropónico de rúcula')
    inv.agregar_sensor(sensor_temp)
    inv.agregar_sensor(sensor_hum)

    inv.leer_todos()
    inv.lecturas_automaticas(n=3)

print(sensor_temp)        # Usa __str__
print(repr(sensor_temp))  # Usa __repr__
