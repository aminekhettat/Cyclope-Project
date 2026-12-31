#include <initializer_list>
#include "BancCourant/jauge.h"
#include <cassert>
#include <cstdio>
using namespace bq56;
struct Bus {
  uint16_t flags=8,current=0,v=3700,soc=50;
  int i=0,erreur=0;
  bool transition=false;
  bool mot(uint8_t reg,uint16_t& mot) {
    constexpr uint8_t seq[]={6,4,0x10,0x1c,6};
    assert(i<5 && reg==seq[i]);
    if (++i==erreur) return false;
    mot=reg==6 ? flags : reg==4 ? v : reg==0x10 ? current : soc;
    if (i==5 && transition) mot^=1;
    return true;
  }
};
int main(){
  for(int n=-32768;n<=32767;++n) {
    Bus b; b.current=uint16_t(n);
    auto m=mesurer(b);
    assert(m.lu && m.ma==n && m.coherent==(n>=-2000 && n<=2000));
    Filtre f;
    auto cible=!m.coherent ? Etat::indisponible : n>20 ? Etat::entrant :
                 n< -20 ? Etat::sortant : Etat::incertain;
    assert(f.lire(m,UINT32_MAX-1500)==(m.coherent ? Etat::incertain : Etat::indisponible));
    f.lire(m,UINT32_MAX-400);
    assert(f.lire(m,699)==cible);
    assert(f.lire(m,700)!=Etat::entrant && f.suite<=1);
  }
  for(int i=1;i<=5;++i){
    Bus b;b.erreur=i;auto m=mesurer(b);assert(!m.lu && !m.coherent && !m.ma);
  }
  for(auto fl : {0,0x28,0x18,0x8008,0x4008}){
    Bus b;b.flags=fl;assert(!mesurer(b).coherent);
  }
  Bus b;b.transition=true;assert(!mesurer(b).coherent);
  b={};b.v=4501;assert(!mesurer(b).coherent);
  b={};b.soc=101;assert(!mesurer(b).coherent);
  Filtre f;Mesure m{true,true,270,8,4000,55};
  f.lire(m,0);f.lire(m,1100);assert(f.lire(m,2200)==Etat::entrant);
  m.ma=-110;assert(f.lire(m,3300)==Etat::incertain);
  f.lire(m,4400);assert(f.lire(m,5500)==Etat::sortant);
  assert(f.lire(m,7400)==Etat::incertain);
  assert(f.lire({},8500)==Etat::indisponible);
  puts("OK — 65536 valeurs signées et seuils, erreurs de lecture, indicateurs, limites, inversion, expiration et débordement.");
}
