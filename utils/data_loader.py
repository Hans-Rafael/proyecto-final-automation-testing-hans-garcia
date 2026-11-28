"""Lectura de datos de prueba desde archivos externos (JSON y CSV)."""
import csv
import json

from utils.config import DATA_DIR


def load_json(filename):
    """Devuelve el contenido de un archivo JSON de la carpeta data/."""
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return json.load(file)


def load_csv(filename):
    """Devuelve las filas de un CSV de la carpeta data/ como lista de diccionarios."""
    with open(DATA_DIR / filename, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))
