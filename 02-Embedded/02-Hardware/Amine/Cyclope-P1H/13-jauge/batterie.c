#include "batterie.h"

static unsigned fort_puis_faible(const uint8_t octets[2]) {
    return 256u * octets[0] + octets[1];
}

Message decoder(Lecture l) {
    Message m = { .etat = INCONNU };
    if (!l.bq_valide || l.age_ms > 2000u) return m;
    unsigned source = l.reg1e & 7u;
    unsigned phase = (l.reg1e >> 3) & 3u;
    unsigned ts = l.reg1f & 7u;
    m.zone_ts = (uint8_t)ts;
    m.limitations = l.reg1d & 0x3cu;
    bool autorise = (l.reg16 & 0x30u) == 0x20u;
    /* TS=1 peut aussi signaler une polarisation absente sur batterie seule. */
    if ((l.reg1f & 0xf8u) || (l.reg1d & 3u) || ts == 7u || ts == 2u ||
        (ts == 1u && source != 0u)) {
        m.etat = DEFAUT;
        return m;
    }
    if (!l.pack_confirme || (source != 0u && source != 4u) ||
        (l.reg1e & 0xe0u) || (l.reg16 & 0x10u) ||
        (phase && (!source || !autorise))) return m;
    if (!source) m.etat = BATTERIE;
    else {
        static const Etat phases[] = {SOURCE_SANS_CHARGE, PHASE_CC, PHASE_CV, PHASE_COMPLEMENT};
        m.etat = phases[phase];
    }
    unsigned v = fort_puis_faible(l.tension);
    unsigned s = fort_puis_faible(l.soc);
    /* Fenêtre d'affichage du prototype 1S, aucune action sur la charge. */
    if (l.jauge_valide && v >= 32000u && v <= 55680u && s <= 25600u) {
        m.millivolts = (v * 5u + 32u) / 64u;
        m.centiemes = (s * 100u + 128u) / 256u;
        m.jauge_disponible = true;
    }
    if (!l.conversion_neuve || !autorise || !(l.reg1d & 0x40u) ||
        (l.reg26 & 0xc0u) != 0x40u || (l.reg27 & 0x40u)) return m;
    unsigned brut = 256u * l.courant[1] + l.courant[0];
    if ((brut & 3u) || brut == 0x8000u) return m;
    int ma = brut >= 32768u ? (int)brut - 65536 : (int)brut;
    if (ma < -7500 || ma > 4000 || (source && ma < 0) || (!source && ma > 0) ||
        (!phase && source && ma > 0)) return m;
    m.milliamperes = ma;
    m.courant_disponible = true;
    return m;
}
