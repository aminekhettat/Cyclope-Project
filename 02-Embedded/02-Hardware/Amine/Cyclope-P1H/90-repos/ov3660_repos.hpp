#pragma once
#include <cstdint>

namespace cyclope {
// Banc uniquement. Le masque est celui des sorties déjà actives, validées sur le module.
enum class Mode : uint8_t { inconnu, D7_D0, D9_D2, D9_D0 };
enum class Etat : uint8_t { refuse, transport, identite, direction, selection, relecture, niveau, bas };
struct Accord {
    Mode mode;
    bool plan_verifie;
    bool capture_arretee;
    bool horloge_active;
    bool maitre_exclusif;
    bool rails_valides;
};
// Bus fournit pret() (délai global et défaut physique), lire et ecrire bornés.
// Toute sortie, y compris sur défaut partiel, doit rejoindre l'arrêt matériel.
template<class Bus>
Etat repos(Bus& b, Accord a) {
    if (!(a.plan_verifie && a.capture_arretee && a.horloge_active &&
          a.maitre_exclusif && a.rails_valides)) return Etat::refuse;
    uint8_t haut, bas;
    switch(a.mode) {
    case Mode::D7_D0: haut=0x73; bas=0xfc; break;
    case Mode::D9_D2: haut=0x7f; bas=0xf0; break;
    case Mode::D9_D0: haut=0x7f; bas=0xfc; break;
    default: return Etat::refuse;
    }
    const auto lire=[&](uint16_t reg,uint8_t& val) {
        return b.pret() && b.lire(reg,val) && b.pret();
    };
    uint8_t x,y;
    if (!lire(0x300a,x) || !lire(0x300b,y)) return Etat::transport;
    if (x!=0x36 || y!=0x60) return Etat::identite;
    if (!lire(0x3017,x) || !lire(0x3018,y)) return Etat::transport;
    if ((x&0x7f)!=haut || (y&0xfc)!=bas) return Etat::direction;
    const uint16_t regs[]={0x301b,0x301a,0x301d,0x301e};
    const uint8_t mask[]={bas,haut,haut,bas};
    uint8_t image[4];
    for (unsigned i=0;i<4;i++) {
        if (!lire(regs[i],image[i])) return Etat::transport;
        if (i>=2 && (image[i]&mask[i])) return Etat::selection;
    }
    // Précharger les zéros, puis immobiliser PCLK et les synchronisations en premier.
    for (unsigned i=0;i<4;i++) {
        uint8_t val=i<2 ? (image[i]&~mask[i]) : (image[i]|mask[i]);
        if (!b.pret() || !b.ecrire(regs[i],val) || !lire(regs[i],x)) return Etat::transport;
        if (x!=val) return Etat::relecture;
    }
    for (int i=0;i<2;i++) {
        if (!lire(0x3051,x) || !lire(0x3052,y)) return Etat::transport;
        if ((x&haut) || (y&bas)) return Etat::niveau;
    }
    return Etat::bas;
}
}
