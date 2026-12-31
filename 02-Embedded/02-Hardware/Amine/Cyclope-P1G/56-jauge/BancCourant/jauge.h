#pragma once
#include <stdint.h>
namespace bq56 {
constexpr uint8_t adresse=0x55;
enum class Etat : uint8_t { indisponible, incertain, entrant, sortant };
struct Mesure {
  bool lu=false, coherent=false;
  int32_t ma=0;
  uint16_t flags=0,mv=0,soc=0;
};
// Les registres standard se lisent par paire, octet faible en premier.
template<class Bus> Mesure mesurer(Bus& b) {
  Mesure m;
  uint16_t avant=0,brut=0;
  if (!b.mot(0x06,avant) || !b.mot(0x04,m.mv) || !b.mot(0x10,brut) ||
      !b.mot(0x1c,m.soc) || !b.mot(0x06,m.flags)) return {};
  m.lu=true;
  m.ma=brut>=32768 ? int32_t(brut)-65536 : int32_t(brut);
  // BAT_DET obligatoire. Rejeter OT, UT, ITPOR, CFGUPMODE et transitions.
  m.coherent=avant==m.flags && (m.flags&0xc038)==8 && m.soc<=100 &&
             m.mv>=2450 && m.mv<=4500 && m.ma>=-2000 && m.ma<=2000;
  return m;
}
struct Filtre {
  Etat ancien=Etat::indisponible;
  uint32_t dernier=0;
  uint8_t suite=0;
  Etat lire(const Mesure& m,uint32_t ms) {
    Etat e=(!m.lu || !m.coherent) ? Etat::indisponible :
      m.ma>20 ? Etat::entrant : m.ma< -20 ? Etat::sortant : Etat::incertain;
    if (e==Etat::indisponible || e==Etat::incertain) {
      suite=0; ancien=e; dernier=ms; return e;
    }
    if (ancien!=e || ms-dernier>1800 || ms-dernier<1000) suite=0;
    ancien=e; dernier=ms;
    if (suite<3) ++suite;
    return suite==3 ? e : Etat::incertain;
  }
};
}
