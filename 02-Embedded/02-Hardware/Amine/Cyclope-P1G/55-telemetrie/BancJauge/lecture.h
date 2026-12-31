#pragma once
#include <stdint.h>

namespace cyclope {
constexpr uint8_t sda=47, scl=48, pgPin=41, resetPin=39;
constexpr uint8_t tca=0x70, max48=0x36;
enum class Etat : uint8_t { inconnu, absent, repos, demande, incoherent };
struct Mesure {
  Etat etat = Etat::inconnu;
  bool jauge = false;
  uint16_t millivolts = 0;
  uint16_t centiemes = 0;
};
inline const char* message(Etat e) {
  switch (e) {
    case Etat::absent: return "Pas de source valide détectée";
    case Etat::repos: return "Alimentation détectée, charge non signalée";
    case Etat::demande: return "Alimentation détectée, charge à confirmer";
    case Etat::incoherent: return "Signaux de charge incohérents";
    default: return "État de charge indisponible";
  }
}
// Le banc est seul maître. Toute configuration de sortie est inattendue.
template<class Bus> Mesure lire(Bus& b) {
  Mesure m;
  uint8_t config=0, pol=0, port=0, vc[2]={}, soc[2]={};
  bool pg=b.pgHaut();
  bool ok=b.lire(tca,3,&config,1) && config==0xff &&
          b.lire(tca,2,&pol,1) && pol==0 && b.lire(tca,0,&port,1);
  if (ok && pg==b.pgHaut()) {
    bool chgHaut=(port&0x80)!=0;
    m.etat=pg ? (chgHaut ? Etat::absent : Etat::incoherent)
              : (chgHaut ? Etat::repos : Etat::demande);
  }
  if (b.lire(max48,2,vc,2) && b.lire(max48,4,soc,2)) {
    uint32_t v=256u*vc[0]+vc[1], q=256u*soc[0]+soc[1];
    // Écarter les valeurs hors enveloppe de banc. Aucune commande de charge.
    if (v>=25600 && v<=57600 && q<=25600) {
      m.jauge=true;
      m.millivolts=(v*5+32)/64;
      m.centiemes=(q*100+128)/256;
    }
  }
  return m;
}
struct Filtre {
  Etat precedent=Etat::inconnu;
  uint8_t suite=0;
  uint32_t dernier=0;
  Etat actualiser(Etat e,uint32_t ms) {
    if (e!=precedent || ms-dernier>1500) suite=0;
    precedent=e;
    dernier=ms;
    if (e==Etat::inconnu || e==Etat::incoherent) { suite=0; return e; }
    if (suite<3) ++suite;
    return suite==3 ? e : Etat::inconnu;
  }
};
}
