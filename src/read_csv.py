import pandas as pd

# Leer el archivo CSV
df = pd.read_csv("data/ventas_week1.csv")

# Mostrar las primeras filas
print("📄 Primeras filas del dataset:")
print(df.head())

# Resumen básico
print("\n📊 Resumen general:")
print(df.describe())

# Calcular columna total por venta
df["total_venta"] = df["cantidad"] * df["precio_unitario"]

# Mostrar totales y resumen agregado
print("\n💰 Totales por producto:")
print(df.groupby("producto")["total_venta"].sum())

print("\n✅ Archivo leído correctamente.")
