#!/usr/bin/env python3
"""Convierte assets/AVENTUR.DAT en assets/graf_data.c.

El juego ya no lee los patrones de la SD: los lleva dentro del binario. Este
script genera el fuente C con los 1024 bytes (64 registros de 16 bytes) para
que `make` los enlace en RODATA.

Uso:
  python tools/gen_graf_data.py [origen.dat] [destino.c]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAT_PATH = os.path.join(ROOT, "assets", "AVENTUR.DAT")
C_PATH = os.path.join(ROOT, "assets", "graf_data.c")

REC = 16
NUM_REG = 64              # 22 tiles de fondo + 42 sprites
SIZE = REC * NUM_REG      # 1024 B, el mismo que GRAF_DATA_SIZE


def generar(origen=DAT_PATH, destino=C_PATH):
    with open(origen, "rb") as f:
        data = f.read()
    if len(data) != SIZE:
        raise SystemExit(
            "%s: se esperaban %d B (%d registros de %d) y hay %d B"
            % (origen, SIZE, NUM_REG, REC, len(data)))

    lineas = [
        "/* Generado por tools/gen_graf_data.py desde assets/AVENTUR.DAT.",
        " * NO EDITAR A MANO: vuelve a ejecutar el generador.",
        " * %d registros de %d bytes (%d bytes en total). */"
        % (len(data) // REC, REC, len(data)),
        '#include "graf_data.h"',
        "",
        "const uint8_t graf_data[GRAF_DATA_SIZE] = {",
    ]
    for i in range(0, len(data), REC):
        trozo = data[i:i + REC]
        lineas.append("    " + ", ".join("0x%02X" % b for b in trozo) + ",")
    lineas.append("};")
    lineas.append("")

    with open(destino, "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(lineas))
    print("%s: %d bytes -> %s" % (origen, len(data), destino))


def main():
    origen = sys.argv[1] if len(sys.argv) > 1 else DAT_PATH
    destino = sys.argv[2] if len(sys.argv) > 2 else C_PATH
    generar(origen, destino)


if __name__ == "__main__":
    main()
