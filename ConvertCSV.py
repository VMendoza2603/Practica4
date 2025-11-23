from Bio import SeqIO
import csv

# Archivos FASTA que descargaste
fasta_files = [
    "especie1.fasta",
    "especie2.fasta"
]

# Información de especies (para id_especie)
# Ajusta si tus IDs son distintos
especies = {
    "especie1": 1,
    "especie2": 2
}

# Archivo CSV de salida (sin id_secuencia)
csv_output = "secuencias.csv"

with open(csv_output, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    # Encabezados SIN id_secuencia
    writer.writerow(["id_especie", "identificador_fasta", "descripcion", "secuencia", "longitud"])

    for fasta in fasta_files:
        especie_nombre = fasta.split(".")[0]  # especie1, especie2
        id_especie = especies[especie_nombre]

        for record in SeqIO.parse(fasta, "fasta"):
            identificador = record.id
            descripcion = record.description
            secuencia = str(record.seq)
            longitud = len(record.seq)

            writer.writerow([id_especie, identificador, descripcion, secuencia, longitud])

print("CSV generado correctamente sin la columna id_secuencia.")
