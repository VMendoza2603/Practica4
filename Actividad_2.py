from Bio import SeqIO

def leer_fasta(ruta_archivo, especie):
    resultados = []

    for registro in SeqIO.parse(ruta_archivo, "fasta"):
        id_fasta = registro.id
        descripcion = registro.description
        secuencia = str(registro.seq)
        longitud = len(registro.seq)

        resultados.append({
            "especie": especie,
            "id_fasta": id_fasta,
            "descripcion": descripcion,
            "secuencia": secuencia,
            "longitud": longitud
        })

    return resultados


# Leer ambos archivos
datos1 = leer_fasta("especie1.fasta", "Especie 1")
datos2 = leer_fasta("especie2.fasta", "Especie 2")

# Imprimir para justificar
for d in datos1 + datos2:
    print("---------------------")
    print("Especie:", d["especie"])
    print("ID FASTA:", d["id_fasta"])
    print("Descripción:", d["descripcion"])
    print("Longitud:", d["longitud"])
