
from pathlib import Path
import csv 

RUTA_CSV = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "usuarios.csv"
)


def leer_usuarios_csv():
    datos = []
    with open(RUTA_CSV, mode='r', encoding='utf-8', newline='') as archivo:
        leer = csv.DictReader(archivo)

        for fila in leer :
            usuario = fila['usuario']
            password = fila['password']
            resultado_esperado = fila['resultado_esperado']
            datos.append((usuario, password, resultado_esperado))
    return datos

