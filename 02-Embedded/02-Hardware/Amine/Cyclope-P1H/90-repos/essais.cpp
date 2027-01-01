#include "ov3660_repos.hpp"
#include <initializer_list>
#include <cassert>
#include <cstdio>
using namespace cyclope;
struct Bus {
    uint8_t r[256]{};
    int appels=0, ecritures=0, panne=0, corruption=0, expiration=0;
    bool pret() const { return !expiration || appels<expiration; }
    bool lire(uint16_t reg,uint8_t& val) {
        assert((reg>>8)==0x30);
        if (++appels==panne) return false;
        val=r[reg&255];
        return true;
    }
    bool ecrire(uint16_t reg,uint8_t val) {
        assert(reg==0x301a||reg==0x301b||reg==0x301d||reg==0x301e);
        if (++appels==panne) return false;
        r[reg&255]=val^(++ecritures==corruption ? 0x10:0);
        return true;
    }
};
int main(){
    unsigned ok=0,bad=0;
    for (Mode m:{Mode::D7_D0,Mode::D9_D2,Mode::D9_D0}) {
        Accord a{m,true,true,true,true,true};
        const uint8_t h=m==Mode::D7_D0?0x73:0x7f;
        const uint8_t l=m==Mode::D9_D2?0xf0:0xfc;
        Bus src;
        Bus pilote;pilote.r[10]=0x36;pilote.r[11]=0x60;
        pilote.r[0x17]=pilote.r[0x18]=0xff;pilote.r[0x2c]=0xc3;
        const Etat init=repos(pilote,a);
        assert(init==(m==Mode::D9_D0 ? Etat::bas : Etat::direction));
        assert(pilote.r[0x17]==0xff&&pilote.r[0x18]==0xff&&pilote.r[0x2c]==0xc3);
        src.r[10]=0x36;src.r[11]=0x60;src.r[0x17]=h;src.r[0x18]=l;
        for(int j=0;j<256;j++){
            Bus b=src;
            b.r[0x1a]=b.r[0x1b]=j;
            b.r[0x1d]=b.r[0x51]=j&~h;
            b.r[0x1e]=b.r[0x52]=j&~l;
            assert(repos(b,a)==Etat::bas && b.appels==20 && b.ecritures==4);
            assert(b.r[0x1a]==(j&~h)&&b.r[0x1b]==(j&~l));
            assert(b.r[0x1d]==(j|h)&&b.r[0x1e]==(j|l));
            ++ok;
        }
        for(int j=1;j<=20;j++){
            Bus b=src;b.panne=j;
            assert(repos(b,a)==Etat::transport&&b.appels==j);++bad;
            b=src;b.expiration=j;
            assert(repos(b,a)==Etat::transport&&b.appels==j);++bad;
        }
        for(int j=1;j<=4;j++){
            Bus b=src;b.corruption=j;
            assert(repos(b,a)==Etat::relecture&&b.ecritures==j);++bad;
        }
        for(int reg:{10,11,0x17,0x18,0x1d,0x1e,0x51,0x52}){
            Bus b=src;b.r[reg]^=0x10;
            assert(repos(b,a)!=Etat::bas && b.ecritures==(reg>=0x51?4:0));++bad;
        }
        for(int j=0;j<32;j++){
            Bus b=src;Accord q{m,bool(j&1),bool(j&2),bool(j&4),bool(j&8),bool(j&16)};
            if(j==31) q.mode=Mode::inconnu;
            assert(repos(b,q)==Etat::refuse&&b.appels==0);++bad;
        }
    }
    std::puts("Table ESP32 vérifiée, 1 profil compatible sous condition et 2 refus de direction");
    printf("%u configurations acceptées, %u rejets attendus, 20 transactions au maximum.\n",ok,bad);
}
