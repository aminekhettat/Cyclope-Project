#include "BancSequence/sequence.h"
#include <cassert>
#include <cstdio>
struct Banc {
 int cas,instant,n=0,checks=0;
 uint8_t reg[4]={0,255,0,255};
 bool libre=false,defaut=false;
 int limite=8;
 uint8_t port()const{return (reg[1]&~reg[3])|(reg[3]&8);}
 void controle(){
  assert((reg[3]&224)==224);
  assert((port()&0x60)==0);
  assert((port()&0x17&~limite)==0);
  if(!(port()&8))assert((limite&23)==23 && port()==23);
 }
 void reset(bool x){
  libre=x;if(!x){reg[1]=255;reg[2]=0;reg[3]=255;}
  controle();
 }
 void attendre(){}
 bool sain(){return ++checks!=instant || cas!=5;}
 bool acces(){
  assert(libre);
  if(++n!=instant)return true;
  if(cas==2){reset(false);reset(true);}
  return cas!=1;
 }
 bool lire(uint8_t r,uint8_t& v){
  if(!acces())return false;
  v=r==0?port():reg[r];
  if(cas==3 && n==instant)v^=1;
  return true;
 }
 bool ecrire(uint8_t r,uint8_t v){
  assert(r==1 || r==3);
  if(!acces())return false;
  reg[r]=v;controle();
  return cas!=4 || n!=instant;
 }
};
bool cycle(Banc& b){
 camera70::Sequence<Banc> cmd(b);
 bool ok=cmd.init();
 const int cible[]={8,9,11,15,31,23,31,15,11,9,8};
 for(int i=1;i<11 && ok;i++){
  b.limite=cible[i-1]|cible[i];
  ok=cmd.avancer();
  if(ok)assert(b.port()==cible[i]);
  if(ok && i==5)for(int j=0;j<10 && ok;j++)ok=cmd.surveiller();
 }
 if(!ok)assert(!b.libre);
 cmd.couper();assert(!b.libre && b.port()==8);
 return ok;
}
int main(){
 Banc ref{0,0};assert(cycle(ref));
 printf("Référence %d transactions, %d contrôles FAULT_N\n",ref.n,ref.checks);
 for(int c=1;c<=5;c++){
  int rejets=0,n=c==5?ref.checks:ref.n;
  for(int i=1;i<=n;i++){
   Banc b{c,i};if(!cycle(b))rejets++;else if(c==2)printf("Reset transparent %d\n",i);
  }
  printf("Cas %d, %d rejets sur %d positions\n",c,rejets,n);
  assert(rejets==(c==2?157:c==3?148:c==4?16:n));
 }
}
