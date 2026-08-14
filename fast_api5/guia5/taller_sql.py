import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "taller.db"


def main():
    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()

    # 1. Crear tabla
    cursor.execute("DROP TABLE IF EXISTS estudiantes")
    cursor.execute(
        """
        CREATE TABLE estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER,
            promedio REAL
        )
        """
    )

    # 2. Insertar varios registros con parámetros
    datos = [
        ("Ana", 22, 4.5),
        ("Carlos", 19, 3.8),
        ("Luisa", 24, 4.8),
        ("Pedro", 21, 4.1),
        ("Marta", 23, 4.6),
    ]
    cursor.executemany(
        "INSERT INTO estudiantes (nombre, edad, promedio) VALUES (?, ?, ?)",
        datos,
    )
    conexion.commit()

    # 3. SELECT, filtro, orden y límite
    print("Todos:", cursor.execute("SELECT * FROM estudiantes").fetchall())
    print("Mayores de 20:", cursor.execute("SELECT * FROM estudiantes WHERE edad > ?", (20,)).fetchall())
    print("Ordenados:", cursor.execute("SELECT * FROM estudiantes ORDER BY promedio DESC").fetchall())
    print("Top 3:", cursor.execute("SELECT * FROM estudiantes ORDER BY promedio DESC LIMIT 3").fetchall())
    print("fetchone:", cursor.execute("SELECT * FROM estudiantes ORDER BY id").fetchone())
    print("fetchall:", cursor.execute("SELECT * FROM estudiantes ORDER BY id").fetchall())

    # 4. UPDATE y DELETE con rowcount
    cursor.execute("UPDATE estudiantes SET promedio = ? WHERE id = ?", (4.9, 2))
    print("UPDATE rowcount:", cursor.rowcount)
    cursor.execute("DELETE FROM estudiantes WHERE id = ?", (3,))
    print("DELETE rowcount:", cursor.rowcount)
    conexion.commit()

    # 5. row_factory y diccionarios
    conexion.row_factory = sqlite3.Row
    fila = conexion.execute("SELECT * FROM estudiantes ORDER BY id").fetchone()
    if fila:
        print("Por nombre de columna:", fila["nombre"])
        print("Como diccionario:", dict(fila))

    # 6. Inyección SQL: SOLO demostración educativa.
    dato = "' OR '1'='1"
    consulta_insegura = f"SELECT * FROM estudiantes WHERE nombre = '{dato}'"
    resultado_inseguro = conexion.execute(consulta_insegura).fetchall()
    print("Resultado consulta insegura:", resultado_inseguro)

    # Consulta corregida: los datos del usuario viajan como parámetros.
    resultado_seguro = conexion.execute(
        "SELECT * FROM estudiantes WHERE nombre = ?",
        (dato,),
    ).fetchall()
    print("Resultado consulta parametrizada:", resultado_seguro)

    conexion.close()


if __name__ == "__main__":
    main()
