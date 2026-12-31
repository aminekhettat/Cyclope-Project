#pragma once
#include <stdint.h>
namespace camera70 {
constexpr uint8_t adresse=0x70;
constexpr uint8_t etapes[]={8,9,11,15,31,23,31,15,11,9,8};
constexpr uint8_t directions[]={247,246,244,240,224,224,224,224,224,224,224};
static_assert(sizeof(etapes)==sizeof(directions));
template<class B> class Sequence {
 B& b;
 unsigned index=0;
 bool actif=false;
 bool valide(uint8_t image,uint8_t config){
  uint8_t x;
  return b.sain() && b.lire(1,x) && x==image &&
   b.lire(3,x) && x==config && b.lire(2,x) && x==0 &&
   b.lire(0,x) && (x&127)==((image&~config)|(config&8)) && b.sain();
 }
public:
 explicit Sequence(B& bus):b(bus){}
 bool couper(){
  b.reset(false);actif=false;return false;
 }
 bool init(){
  couper();index=0;
  b.attendre();b.reset(true);b.attendre();
  if(!valide(255,255) || !b.ecrire(1,8) || !valide(8,255) ||
     !b.ecrire(3,directions[0]) || !valide(8,directions[0]))return couper();
  actif=true;return true;
 }
 bool surveiller(){
  if(!actif || !valide(etapes[index],directions[index]))return couper();
  return true;
 }
 bool avancer(){
  if(index+1>=sizeof(etapes) || !surveiller())return couper();
  ++index;
  if(!b.ecrire(1,etapes[index]))return couper();
  if(directions[index]!=directions[index-1]){
   if(!valide(etapes[index],directions[index-1]) ||
      !b.ecrire(3,directions[index]))return couper();
  }
  return surveiller();
 }
};
}
