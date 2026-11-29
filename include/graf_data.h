#ifndef GRAF_DATA_H
#define GRAF_DATA_H

#include <stdint.h>

/* Patrones 8x8 (2 planos de 8 B) empaquetados en el binario.
 * Orden: 22 registros de fondo (tiles 0x80..0x95) + 42 de sprite (0..41).
 * Se genera desde assets/AVENTUR.DAT con tools/gen_graf_data.py. */
#define GRAF_DATA_SIZE 1024

extern const uint8_t graf_data[GRAF_DATA_SIZE];

#endif
