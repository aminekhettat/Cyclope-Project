#include "depart.hpp"
#include <cassert>
#include <cstdio>
using namespace cyclope;
constexpr int n=static_cast<int>(Etape::nombre);
struct Carte {
    int panne=-1, parasite=-1, rail=-1, appels=0, tests=0, q=0;
    bool bas=true, premature=false, autorise=false, coupe=false;
    bool rails_valides(){return tests++!=rail;}
    void front(){
        if(!bas) q=(q==0?1:2);
        if(q==2 && !autorise) premature=true;
    }
    bool executer(Etape e){
        const int i=appels++;
        if(i==parasite) front();
        if(i==panne) return false;
        switch(e){
        case Etape::liberer_gpio12: bas=false;break;
        case Etape::verifier_00: return q==0;
        case Etape::premier_front: front();break;
        case Etape::verifier_10: case Etape::verifier_10_avant_front:return q==1;
        case Etape::verifier_pwdn_bas:return q>=1;
        case Etape::second_front:autorise=true;front();break;
        case Etape::verifier_11:case Etape::confirmer_11:return q==2;
        default: break;
        }
        return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::reset_physique_bas){bas=true;q=0;}
        if(o==Ordre::mesurer_io) coupe=true;
        return true;
    }
};
int main(){
    int total=0,succes=0,early=0;
    for(int p=-1;p<n;++p)for(int a=-1;a<n;++a)for(int r=-1;r<2*n;++r){
        Carte c;c.panne=p;c.parasite=a;c.rail=r;bool jeton=true;
        auto d=demarrer(c,jeton);++total;
        assert(!jeton);
        if(d.pret){++succes;assert(p<0 && r<0 && c.q==2);}
        else assert(c.coupe && c.bas && c.q==0);
        if(c.premature)++early;
        if(p<0 && r<0)std::printf("parasite %d pret %d liberation_precoce %d\n",a,d.pret,c.premature);
        assert(!demarrer(c,jeton).pret && c.coupe && c.bas);
    }
    assert(total==9537 && succes==8 && early==1020);
    std::printf("cas %d succes %d liberation_precoce %d\n",total,succes,early);
}
