import pandas as pd
import matplotlib.pyplot as plt

# Leer el dataset
df = pd.read_csv("data/ventas_week1.csv")

# Calcular total por venta
df["total_venta"] = df["cantidad"] * df["precio_unitario"]

# Calcular medidas de tendencia central
mean_total = df["total_venta"].mean()
median_total = df["total_venta"].median()
mode_producto = df["producto"].mode()[0]

# Mostrar valores
print("📊 MEDIDAS DE TENDENCIA CENTRAL\n")
print(f"Media de total_venta: {mean_total:.2f}")
print(f"Mediana de total_venta: {median_total:.2f}")
print(f"Producto más vendido (moda): {mode_producto}")

# Crear histograma
plt.figure(figsize=(7,4))
plt.hist(df["total_venta"], bins=8, edgecolor="black")
plt.axvline(mean_total, color='red', linestyle='--', label=f"Mean: {mean_total:.0f}")
plt.axvline(median_total, color='green', linestyle='--', label=f"Median: {median_total:.0f}")
plt.title("Distribution of Total Sales")
plt.xlabel("Total per Sale ($)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()

# Mostrar gráfico
plt.show()