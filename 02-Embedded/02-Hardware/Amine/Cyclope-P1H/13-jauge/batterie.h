#ifndef CYCLOPE_BATTERIE_H
#define CYCLOPE_BATTERIE_H
#include <stdbool.h>
#include <stdint.h>

enum { MAX17048_ADDR = 0x36, BQ25628_ADDR = 0x6a };
typedef enum {
    INCONNU, DEFAUT, BATTERIE, SOURCE_SANS_CHARGE,
    PHASE_CC, PHASE_CV, PHASE_COMPLEMENT
} Etat;

typedef struct {
    /* Deux lectures concordantes des états, avant et après conversion. */
    bool bq_valide, pack_confirme, jauge_valide, conversion_neuve;
    uint32_t age_ms; /* Depuis la dernière acquisition cohérente, horloge monotone. */
    uint8_t reg16, reg1d, reg1e, reg1f, reg26, reg27;
    uint8_t courant[2]; /* BQ 0x2a, octet faible en premier */
    uint8_t tension[2], soc[2]; /* MAX 0x02 et 0x04, octet fort en premier */
} Lecture;

typedef struct {
    Etat etat;
    bool jauge_disponible, courant_disponible;
    uint8_t zone_ts, limitations; /* TS_STAT puis TREG/VSYS/IINDPM/VINDPM inchangés. */
    unsigned millivolts, centiemes;
    int milliamperes;
} Message;

Message decoder(Lecture l);
#endif
