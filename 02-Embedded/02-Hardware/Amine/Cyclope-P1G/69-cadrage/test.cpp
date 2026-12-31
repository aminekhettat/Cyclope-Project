#include "cadre.h"
#include <vector>
#include <cassert>
#include <cstdio>
int main(){
 using namespace cadre;
 std::vector<uint8_t> v(total+64,0xad),reference(bloc);
 auto p=v.data()+32;
 assert(!ranger(nullptr,total,1024,768));
 assert(!ranger(p,total-1,1024,768));
 assert(!ranger(p,total,640,640));
 assert(!ranger(p,total,1024,767));
 uint32_t x=19;
 for(int k=0;k<32;k++){
  for(size_t j=0;j<source;j++){ x=x*1664525u+1013904223u;p[j]=x>>24;}
  for(int y=0;y<640;y++)
   memcpy(reference.data()+1280*y,p+(y+64)*2048+384,1280);
  assert(ranger(p,total,1024,768));
  assert(memcmp(reference.data(),p+bloc,bloc)==0);
  for(int i=0;i<32;i++)assert(v[i]==0xad && p[total+i]==0xad);
 }
 int n=0;
 for(uint32_t t:{0u,42u,0xffffffb0u})
  for(uint32_t periode:{100u,200u})
   for(uint32_t i=0;i<=1000;i++){
    auto a=pause(t,t+i,periode);
    assert(a+i==(i>periode?i:periode));
    n++;
   }
 printf("32 images RGB565, 4 refus, %d durées validées\n",n);
}
