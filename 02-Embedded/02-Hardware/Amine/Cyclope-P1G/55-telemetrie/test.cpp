#include "BancJauge/lecture.h"
#include <cassert>
#include <cstdio>
using namespace cyclope;
struct FauxBus {
  uint8_t port=0, config=255, pol=0;
  bool pg=false, instable=false;
  unsigned compteur=0, panne=0;
  uint16_t vc=47360, soc=12864;
  bool pgHaut() { bool p=pg; if (instable) pg=!pg; return p; }
  bool lire(uint8_t adr,uint8_t reg,uint8_t *dst,uint8_t n) {
    if (++compteur==panne) return false;
    if (adr==0x70) {
      assert(n==1 && (reg==3 || reg==2 || reg==0));
      *dst=reg==3 ? config : reg==2 ? pol : port;
    } else {
      assert(adr==0x36 && n==2 && (reg==2 || reg==4));
      uint16_t mot=reg==2 ? vc : soc;
      dst[0]=mot>>8; dst[1]=mot&255;
    }
    return true;
  }
};
int main() {
  for (int port=0;port<256;++port) for(int pg=0;pg<2;++pg) {
    FauxBus b; b.port=port; b.pg=pg;
    auto m=lire(b);
    assert(b.compteur==5 && m.jauge && m.millivolts==3700 && m.centiemes==5025);
    assert(m.etat==(pg ? (port>=128 ? Etat::absent : Etat::incoherent) :
                         (port>=128 ? Etat::repos : Etat::demande)));
  }
  for(unsigned i=1;i<=5;++i) {
    FauxBus b; b.panne=i;
    auto m=lire(b);
    assert(m.jauge==(i<=3) && m.etat==(i<=3 ? Etat::inconnu : Etat::demande));
    if (!m.jauge) assert(!m.millivolts && !m.centiemes);
  }
  for (unsigned i=0;i<256;++i) {
    FauxBus b; b.config=i;
    assert((lire(b).etat==Etat::demande)==(i==255));
    b.config=255; b.pol=i;
    assert((lire(b).etat==Etat::demande)==(i==0));
  }
  for(unsigned i=0;i<65536;++i) {
    FauxBus b; b.vc=i;
    assert(lire(b).jauge==(i>=25600 && i<=57600));
    b.vc=47360; b.soc=i;
    assert(lire(b).jauge==(i<=25600));
  }
  FauxBus b; b.instable=true;
  assert(lire(b).etat==Etat::inconnu);
  Filtre f;
  assert(f.actualiser(Etat::repos,UINT32_MAX-1200)==Etat::inconnu);
  assert(f.actualiser(Etat::repos,UINT32_MAX-200)==Etat::inconnu);
  assert(f.actualiser(Etat::repos,799)==Etat::repos);
  assert(f.actualiser(Etat::repos,2300)==Etat::inconnu);
  assert(f.actualiser(Etat::incoherent,3300)==Etat::incoherent);
  assert(f.actualiser(Etat::demande,4300)==Etat::inconnu);
  assert(f.actualiser(Etat::demande,5300)==Etat::inconnu);
  assert(f.actualiser(Etat::demande,6300)==Etat::demande);
  assert(f.actualiser(Etat::inconnu,7300)==Etat::inconnu);
  assert(f.actualiser(Etat::demande,8300)==Etat::inconnu);
  puts("OK — 512 états PG/port, 5 erreurs I2C, 512 configurations et polarités, 131072 mots de jauge, PG instable, filtre et débordement.");
}
