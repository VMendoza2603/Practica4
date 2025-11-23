import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Conexión a PostgreSQL
# -----------------------------
conexion = psycopg2.connect(
    user="postgres",
    password="59371" ,  # <-- CAMBIAR AQUÍ
    host="localhost",
    database="genetica_comparada"
)

cursor = conexion.cursor()

# -----------------------------
# 2. Consultar la vista comparacion_gc
# -----------------------------
query = """
    SELECT especie, identificador_fasta, gc_porcentaje
    FROM comparacion_gc;
"""

cursor.execute(query)
data = cursor.fetchall()

# Convertir a DataFrame
df = pd.DataFrame(data, columns=["especie", "identificador_fasta", "gc_porcentaje"])

print(df)

# -----------------------------
# 3. Exportar a CSV
# -----------------------------
df.to_csv("comparacion_gc.csv", index=False)
print("\nArchivo CSV generado: comparacion_gc.csv")

# -----------------------------
# 4. Gráfico de barras
# -----------------------------
plt.figure(figsize=(10, 5))
plt.bar(df["identificador_fasta"], df["gc_porcentaje"])
plt.xticks(rotation=90)
plt.xlabel("ID de Secuencia")
plt.ylabel("GC %")
plt.title("Comparación del contenido GC por secuencia")
plt.tight_layout()
plt.savefig("grafico_gc.png")
plt.show()

print("\nGráfico guardado como: grafico_gc.png")

# -----------------------------
# 5. Cerrar conexión
# -----------------------------
cursor.close()
conexion.close()
