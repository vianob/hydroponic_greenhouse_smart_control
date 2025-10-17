import csv
from datetime import date, timedelta
import random

# Crear lista de productos ficticios
productos = ["Fertilizante", "Sensor de humedad", "Sensor de temperatura", "Bomba de agua", "Controlador"]

# Crear 10 registros
data = []
fecha_inicio = date(2025, 10, 1)
for i in range(1, 11):
    producto = random.choice(productos)
    cantidad = random.randint(1, 5)
    precio_unitario = round(random.uniform(1500, 8000), 2)
    fecha = fecha_inicio + timedelta(days=i)
    data.append([i, producto, cantidad, precio_unitario, fecha])

# Crear carpeta data si no existe
import os
os.makedirs("data", exist_ok=True)

# Guardar CSV
with open("data/ventas_week1.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["id_venta", "producto", "cantidad", "precio_unitario", "fecha"])
    writer.writerows(data)

print("Archivo ventas_week1.csv creado con éxito ✅")
