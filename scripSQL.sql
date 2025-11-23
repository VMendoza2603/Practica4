-- Database:  genetica_comparada

-- DROP DATABASE IF EXISTS " genetica_comparada";

CREATE DATABASE " genetica_comparada"
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'Spanish_Spain.1252'
    LC_CTYPE = 'Spanish_Spain.1252'
    LOCALE_PROVIDER = 'libc'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;


CREATE TABLE especies (
    id_especie SERIAL PRIMARY KEY,
    nombre_comun VARCHAR(100),
    nombre_cientifico VARCHAR(150),
    reino VARCHAR(50)
);

CREATE TABLE secuencias (
    id_secuencia SERIAL PRIMARY KEY,
    id_especie INT NOT NULL,
    identificador_fasta VARCHAR(200),
    descripcion TEXT,
    secuencia TEXT NOT NULL,
    longitud INT,
    FOREIGN KEY (id_especie) REFERENCES especies(id_especie)
);

select * from especies

INSERT INTO especies (id_especie, nombre_comun, nombre_cientifico, reino)
VALUES
(1, 'Maíz', 'Zea mays', 'Planta'),
(2, 'Gusano cogollero', 'Spodoptera frugiperda', 'Animal');


select * from secuencias

--Obtener la longitud de cada secuencia
SELECT 
    id_secuencia,
    id_especie,
    longitud
FROM secuencias;

--Comparar promedios y valores extremos por especie.

SELECT 
    id_especie,
    AVG(longitud) AS promedio_longitud,
    MIN(longitud) AS longitud_minima,
    MAX(longitud) AS longitud_maxima
FROM secuencias
GROUP BY id_especie
ORDER BY id_especie;


--Crear una función SQL para calcular el porcentaje de bases GC.

CREATE OR REPLACE FUNCTION gc_porcentaje(seq TEXT)
RETURNS NUMERIC AS $$
DECLARE
    g_count INT;
    c_count INT;
    total INT;
BEGIN
    -- Contar bases G y C
    g_count := LENGTH(seq) - LENGTH(REPLACE(seq, 'G', ''));
    c_count := LENGTH(seq) - LENGTH(REPLACE(seq, 'C', ''));

    total := LENGTH(seq);

    IF total = 0 THEN
        RETURN 0;
    END IF;

    RETURN ((g_count + c_count) * 100.0) / total;
END;
$$ LANGUAGE plpgsql;


--Crear una vista comparacion_gc que muestre especie, ID y GC%.
CREATE OR REPLACE VIEW comparacion_gc AS
SELECT
    s.id_secuencia,
    s.id_especie,
    s.identificador_fasta,
    gc_porcentaje(s.secuencia) AS porcentaje_gc
FROM secuencias s;


SELECT * FROM comparacion_gc ORDER BY porcentaje_gc DESC;

--¿Qué especie tiene mayor contenido GC?
SELECT 
    id_especie,
    AVG(porcentaje_gc) AS gc_promedio
FROM comparacion_gc
GROUP BY id_especie
ORDER BY gc_promedio DESC;

--Crear un trigger que impida almacenar secuencias con menos de 100 bases.

CREATE OR REPLACE FUNCTION validar_longitud_secuencia()
RETURNS trigger AS $$
BEGIN
    IF length(NEW.secuencia) < 100 THEN
        RAISE EXCEPTION 'Error: la secuencia debe tener al menos 100 bases.';
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_validar_longitud_secuencia
BEFORE INSERT OR UPDATE ON secuencias
FOR EACH ROW
EXECUTE FUNCTION validar_longitud_secuencia();



