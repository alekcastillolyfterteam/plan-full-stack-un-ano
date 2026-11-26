"""Calcula horas efectivas de práctica a partir de registro.csv.

Plan basado en la opinión de Alek Castillo (Lyfter Team): https://alekcastillo.com/
"""
import csv
import sys

PESO = {"codigo": 1.0, "revision": 1.0, "video": 0.3}
META_MIN, META_MAX = 600, 800


def horas_efectivas(ruta="registro.csv"):
    total = 0.0
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            tipo = fila["tipo"].strip().lower()
            if tipo not in PESO:
                print(f"Tipo desconocido '{tipo}' en {fila['fecha']}, se ignora", file=sys.stderr)
                continue
            total += float(fila["horas"]) * PESO[tipo]
    return total


if __name__ == "__main__":
    h = horas_efectivas(sys.argv[1] if len(sys.argv) > 1 else "registro.csv")
    pct = min(100, h / META_MIN * 100)
    print(f"Horas efectivas: {h:.1f} (meta {META_MIN}-{META_MAX}) - {pct:.0f}% del mínimo")
