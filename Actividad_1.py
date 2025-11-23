#Identifica: ID, encabezado, cadena de secuencia y longitud.
def analizar_fasta(ruta_archivo):
    with open(ruta_archivo, "r") as f:
        lineas = f.readlines()

    # Encabezado (primera línea que empieza con ">")
    encabezado = lineas[0].strip()

    # ID: es la primera palabra después de ">"
    id_fasta = encabezado[1:].split()[0]

    # Secuencia: unir todas las líneas ignorando el encabezado
    secuencia = "".join([linea.strip() for linea in lineas[1:]])

    # Longitud de la cadena
    longitud = len(secuencia)

    return {
        "archivo": ruta_archivo,
        "ID": id_fasta,
        "encabezado": encabezado,
        "longitud": longitud,
        "secuencia": secuencia[:100] + "..."  # solo para mostrar un fragmento
    }


# Analizar los dos archivos descargados
especie1 = analizar_fasta("especie1.fasta")
especie2 = analizar_fasta("especie2.fasta")

print("=== ESPECIE 1 ===")
for k, v in especie1.items():
    print(f"{k}: {v}")

print("\n=== ESPECIE 2 ===")
for k, v in especie2.items():
    print(f"{k}: {v}")

