#include <initializer_list>
#include "vigilance.h"
#include <cassert>
#include <cstdio>
using namespace suivi;
int main(){
 for(uint64_t t:{1000000ULL,4294967290ULL,14400000000ULL}){
  Etat e;assert(e.ouvrir(t));assert(!e.ouvrir(t));
  assert(!e.recente(t,t-1) && !e.recente(t,t+1));
  assert(e.recente(t+ageMax,t) && !e.recente(t+ageMax+1,t));
  assert(e.confirmer(t+200,t));
  assert(!e.recente(t+300,t));
  e.fermer();assert(!e.recente(t+301,t+250));
  assert(e.ouvrir(t+400));assert(!e.recente(t+401,t+300));
  assert(!e.confirmer(t+400+silence,t+silence));
  assert(e.defaut && !e.autoriser(t+2*silence,true));
 }
 puts("cas;temps_ms;front;images;defaut");
 for(int i=0;i<10;i++){
  Etat e;
  for(unsigned ms=3300;ms<8000;ms+=50){
   uint64_t t=ms*1000ULL;
   if(ms==3500 && i!=1)assert(e.ouvrir(t));
   if(ms==4100 && i==6)e.fermer();
   bool gele=ms>=4100;
   bool image=e.actif && ms%200==0 && !e.defaut;
   if(image && !(gele && (i==2 || i==3 || i==4 || i==7 || i==8))){
    uint64_t photo=t-40000;
    if(gele && i==5)photo=e.dernier;
    if(gele && i==9)photo=t-400000;
    if(e.recente(t,photo))assert(e.confirmer(t,photo));
   }
   if(gele && i==8 && ms==4200)assert(!e.confirmer(t,t-400000));
   bool front=!(i==4 && gele) && e.autoriser(t,!(i==3 && gele));
   if(front && gele && i==2)assert(ms<4650);
   printf("%d;%u;%d;%u;%d\n",i,ms,front,e.compteur,e.defaut);
  }
  assert(e.defaut==(i==2 || i==3 || i==5 || i==7 || i==8 || i==9));
 }
}
