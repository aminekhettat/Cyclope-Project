#include "depart.hpp"
#include <cassert>
#include <cstdio>
using namespace cyclope;
constexpr int n=static_cast<int>(Etape::nombre);
struct Carte {
    int panne=-1, parasite=-1, rail=-1, appels=0, tests=0;
    bool bas=true, run=false, q=false, coupe=false, avance=false, autorise=false;
    Mesures temps{2000,1000,100000,32000,32000,20000};
    bool rails_valides(){return tests++!=rail;}
    // Une impulsion isolée entre étapes, hors fenêtre CLK2.
    void front(){run=true; if(q && !autorise)avance=true;}
    bool executer(Etape e,Mesures& m){
        const int i=appels++;
        if(i==parasite)front();
        if(i==panne)return false;
        m=temps;
        switch(e){
        case Etape::verifier_00:return !run && !q;
        case Etape::impulsion_1us:front();break;
        case Etape::verifier_10:case Etape::verifier_10_avant_confirmation:return run && !q;
        case Etape::verifier_pwdn_bas:return run;
        case Etape::confirmer_gpio12_puis_38:
            autorise=true; bas=false;q=run;front();break;
        case Etape::verifier_11:case Etape::confirmer_11:return q && run;
        default: break;
        }
        return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::reset_physique_bas){bas=true;q=false;}
        if(o==Ordre::couper_coeur)run=false;
        if(o==Ordre::mesurer_io)coupe=true;
        return true;
    }
};
int main(){
    int total=0,succes=0,early=0;
    for(int p=-1;p<n;++p)for(int a=-1;a<n;++a)for(int r=-1;r<2*n;++r){
        Carte c;c.panne=p;c.parasite=a;c.rail=r;bool jeton=true;
        auto d=demarrer(c,jeton);++total;
        assert(!jeton);
        if(d.pret){++succes;assert(p<0 && r<0 && c.q && c.run);}
        else assert(c.coupe && c.bas && !c.q && !c.run);
        if(c.avance)++early;
        assert(!demarrer(c,jeton).pret && c.coupe && c.bas);
    }
    std::printf("cas logiques %d retours pret %d avance dans automate ideal %d\n",total,succes,early);
    int valides=0,essais=0;
    unsigned td[]={1999,2000,2001},ti[]={499,500,1000,1500,1501},to[]={49999,50000,100000,200000,200001},th[]={30999,31000,32000,35000,35001},tb[]={31999,32000,32001},tr[]={11999,12000,20000,28100,28101};
    for(auto d:td)for(auto i:ti)for(auto o:to)for(auto h:th)for(auto b:tb)for(auto r:tr){
        Carte c;c.temps={d,i,o,h,b,r};bool jeton=true;
        bool pret=demarrer(c,jeton).pret;
        assert(pret==(d!=1999 && i!=499 && i!=1501 && o!=49999 && o!=200001 && h!=30999 && h!=35001 && b!=31999 && r!=11999 && r!=28101));
        if(!pret)assert(c.coupe && c.bas && !c.run && !c.q);
        ++essais;valides+=pret;
    }
    assert(total==9537 && succes==13 && early==0);assert(valides==324 && essais==5625);
    std::printf("frontieres temporelles %d admises %d refusees %d\n",essais,valides,essais-valides);
}
