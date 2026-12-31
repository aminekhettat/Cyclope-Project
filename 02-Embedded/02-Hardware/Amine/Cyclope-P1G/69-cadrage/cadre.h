#pragma once
#include <stdint.h>
#include <stddef.h>
#include <string.h>
namespace cadre {
constexpr size_t cote=640, ligne=cote*2, bloc=ligne*cote;
constexpr size_t total=2*bloc, source=1024*768*2;
static_assert(total>=source && bloc%16==0,"alignement");
inline bool ranger(uint8_t *p,size_t capacite,size_t w,size_t h){
 if(!p || capacite<total || w!=1024 || h!=768) return false;
 // La destination suit toujours la source, donc commencer par le bas.
 for(size_t y=cote;y-->0;){
  const size_t debut=2*((64+y)*1024+192);
  memmove(p+bloc+y*ligne,p+debut,ligne);
 }
 return true;
}
inline uint32_t pause(uint32_t debut,uint32_t fin,uint32_t periode){
 const uint32_t duree=fin-debut;
 return duree>=periode ? 0 : periode-duree;
}
}
