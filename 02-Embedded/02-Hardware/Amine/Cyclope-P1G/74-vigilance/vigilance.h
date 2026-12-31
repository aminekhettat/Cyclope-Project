#pragma once
#include <stdint.h>
namespace suivi {
constexpr uint64_t ageMax=350000, silence=650000, periode=200000;
struct Etat {
 uint64_t ouverture=0,depuis=0,dernier=0,front=0;
 uint32_t compteur=0;
 bool actif=false,defaut=false;
 bool ouvrir(uint64_t t){
  if(actif || defaut)return false;
  actif=true;ouverture=depuis=t;return true;
 }
 bool recente(uint64_t t,uint64_t photo)const{
  return actif && !defaut && photo>=ouverture && photo>dernier && photo<=t && t-photo<=ageMax;
 }
 bool confirmer(uint64_t t,uint64_t photo){
  if(!recente(t,photo)){defaut=true;return false;}
  if(t-depuis>=silence){defaut=true;return false;}
  dernier=photo;depuis=t;++compteur;return true;
 }
 void fermer(){actif=false;}
 bool autoriser(uint64_t t,bool sain){
  if(!sain || (actif && t-depuis>=silence))defaut=true;
  if(defaut || t-front<periode)return false;
  front=t;return true;
 }
};
}
