#pragma once
#include <stdint.h>
#include <stddef.h>
#include <string.h>

// Sous-ensemble JPEG séquentiel du banc caméra. Aucune allocation dans le décodeur.
namespace carre {
struct Entree {
 const uint8_t *p,*fin;
 unsigned reste=0,octet=0;
 int lire(unsigned n){
  int x=0;
  while(n--){
   if(!reste){
    if(p==fin)return -1;
    octet=*p++;
    if(octet==255 && (p==fin || *p++!=0))return -1;
    reste=8;
   }
   x=(x<<1)|((octet>>--reste)&1);
  }
  return x;
 }
};
struct Sortie {
 uint8_t *p,*fin;
 unsigned n=0,v=0;
 bool copier(const uint8_t *s,size_t len){
  if(len>size_t(fin-p))return false;
  memcpy(p,s,len);p+=len;return true;
 }
 bool bits(unsigned x,unsigned len){
  if(len>16)return false;
  v=(v<<len)|(x&((1u<<len)-1));n+=len;
  while(n>=8){
   uint8_t b=uint8_t(v>>(n-=8));
   if(p==fin)return false;
   *p++=b;
   if(b==255){if(p==fin)return false;*p++=0;}
  }
  return true;
 }
};
struct Table {
 const uint8_t *compte=nullptr,*val=nullptr;
 int symbole(Entree &in,Sortie *out)const{
  unsigned code=0,debut=0,pos=0;
  for(unsigned i=0;i<16;i++){
   int bit=in.lire(1);if(bit<0)return -1;
   code=(code<<1)|unsigned(bit);
   if(code>=debut && code-debut<compte[i]){
    if(out && !out->bits(code,i+1))return -1;
    return val[pos+code-debut];
   }
   pos+=compte[i];debut=(debut+compte[i])<<1;
  }
  return -1;
 }
 bool emettre(Sortie &out,unsigned cat)const{
  unsigned code=0,pos=0;
  for(unsigned i=0;i<16;i++){
   for(unsigned j=0;j<compte[i];j++,pos++,code++)
    if(val[pos]==cat)return out.bits(code,i+1);
   code<<=1;
  }
  return false;
 }
};
struct Composante {
 int precedent=0,emis=0;
 unsigned blocs=0;
 Table dc,ac;
 bool bloc(Entree &in,Sortie *out){
  int k=dc.symbole(in,nullptr);if(k<0 || k>11)return false;
  int diff=in.lire(k);if(diff<0)return false;
  if(k && diff<(1<<(k-1)))diff-=(1<<k)-1;
  precedent+=diff;
  if(precedent< -1024 || precedent>1023)return false;
  if(out){
   int d=precedent-emis;emis=precedent;
   unsigned n=0;
   for(int a=d<0?-d:d;a;a>>=1)n++;
   if(!dc.emettre(*out,n) || !out->bits(unsigned(d<0?d-1:d),n))return false;
  }
  for(unsigned i=1;i<64;){
   int a=ac.symbole(in,out);if(a<0)return false;
   if(!a)return true;
   unsigned taille=a&15;
   i+=unsigned(a>>4)+1;
   if(i>64 || taille>10 || (!taille && a!=240))return false;
   int x=in.lire(taille);
   if(x<0 || (out && !out->bits(unsigned(x),taille)))return false;
  }
  return true;
 }
};
inline unsigned mot(const uint8_t *p){return unsigned(p[0])*256+p[1];}
inline bool couper(const uint8_t *src,size_t len,uint8_t *dst,size_t cap,size_t &taille){
 taille=0;
 if(!src || !dst || len<4 || mot(src)!=0xffd8 || len>2097152 || cap<4)return false;
 Sortie out{dst,dst+cap};
 if(!out.copier(src,2))return false;
 const uint8_t *p=src+2,*fin=src+len;
 Table tables[2][2];Composante c[3];
 unsigned w=0,h=0,quant=0,besoin=0;
 while(fin-p>=4){
  if(p[0]!=255)return false;
  unsigned id=p[1],l=mot(p+2);
  if(l<2 || size_t(fin-p)<l+2)return false;
  const uint8_t *q=p+4,*suite=p+l+2;
  if(id==0xc0){
   if(w || l!=17 || q[0]!=8 || mot(q+1)!=768 || mot(q+3)!=1024 || q[5]!=3)return false;
   if(q[7]!=0x22 && q[7]!=0x21 && q[7]!=0x11)return false;
   w=8*(q[7]>>4);h=8*(q[7]&15);
   for(unsigned i=0;i<3;i++){
    const uint8_t *a=q+6+3*i;
    if(a[0]!=i+1 || (i && a[1]!=0x11) || a[2]>3)return false;
    c[i].blocs=i?1:w*h/64;besoin|=1u<<a[2];
   }
  }else if(id==0xdb){
   while(q<suite){
    if(suite-q<65 || *q>3)return false;
    quant|=1u<<*q++;
    for(int j=0;j<64;j++)if(!*q++)return false;
   }
  }else if(id==0xc4){
   while(q<suite){
    if(suite-q<17 || (*q&0xee))return false;
    unsigned t=*q++;Table &tab=tables[t>>4][t&1];
    tab.compte=q;tab.val=q+16;
    unsigned n=0,dispo=1;
    for(int i=0;i<16;i++){
     if(2*dispo<=q[i])return false;
     dispo=2*dispo-q[i];n+=q[i];
    }
    q+=16;
    if(n==0 || n>256 || suite-q<int(n))return false;
    q+=n;
   }
  }else if(id==0xda){
   if(!w || l!=12 || q[0]!=3 || q[7]!=0 || q[8]!=63 || q[9]!=0 || (quant&besoin)!=besoin)return false;
   for(unsigned i=0;i<3;i++){
    unsigned t=q[2+2*i];if(q[1+2*i]!=i+1 || (t&0xee))return false;
    c[i].dc=tables[0][t>>4];c[i].ac=tables[1][t&1];
    if(!c[i].dc.val || !c[i].ac.val)return false;
   }
   if(!out.copier(p,l+2))return false;
   Entree in{suite,fin};
   for(unsigned y=0;y<768;y+=h)
    for(unsigned x=0;x<1024;x+=w){
     bool garder=x>=192 && x<832 && y>=64 && y<704;
     for(auto &canal:c)for(unsigned j=0;j<canal.blocs;j++)
      if(!canal.bloc(in,garder?&out:nullptr))return false;
    }
   if(fin-in.p!=2 || mot(in.p)!=0xffd9 || !out.bits(255,(8-out.n)%8) || !out.copier(in.p,2))return false;
   taille=size_t(out.p-dst);return true;
  }else if((id>=0xe0 && id<=0xef)||id==0xfe){
   p=suite;continue;
  }else return false;
  uint8_t *debut=out.p;
  if(!out.copier(p,l+2))return false;
  if(id==0xc0){debut[5]=debut[7]=2;debut[6]=debut[8]=128;}
  p=suite;
 }
 return false;
}
}
