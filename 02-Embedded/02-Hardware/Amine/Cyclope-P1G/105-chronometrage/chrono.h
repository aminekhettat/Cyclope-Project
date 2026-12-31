#pragma once
#include <stdint.h>
#include <stdio.h>
namespace banc105 {
struct Mesure {
 uint64_t debut=0, photo=0, recu=0, traite=0, fin=0;
 uint32_t numero=0, octets=0;
 bool valide()const{
  return numero && octets && debut<=recu && photo<=recu && recu<=traite && traite<=fin;
 }
 bool joindre(char *buf,size_t capacite,int n)const{
  if(n<4 || size_t(n)>=capacite)return false;
  if(!numero)return true;
  if(!valide())return false;
  int m=snprintf(buf+n-2,capacite-n+2,
   "X-Banc-Prev: %lu,%llu,%llu,%llu,%llu,%llu,%lu\r\n\r\n",
   (unsigned long)numero,(unsigned long long)debut,(unsigned long long)photo,
   (unsigned long long)recu,(unsigned long long)traite,(unsigned long long)fin,
   (unsigned long)octets);
  return m>0 && size_t(m)<capacite-n+2;
 }
};
}
