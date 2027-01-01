#include "geste.hpp"
#include <cassert>
#include <array>
#include <iostream>
using namespace cyclope::h168;
using P=Preuve;
constexpr auto nul=Action::rien;
struct Banc {
    Geste g{1};
    unsigned id=0;
    Action envoyer(P p,unsigned t){return g.traiter({t,1,++id,p});}
    void initialiser(){
        assert(envoyer(P::purge_libre,50000)==nul);
        assert(envoyer(P::pression,100000)==nul);
    }
    void allumer(){
        initialiser();
        assert(envoyer(P::maintien,2100000)==nul);
        assert(envoyer(P::liberation,2200000)==Action::lancer);
    }
};
int main(){
    std::cout<<"Groupe;Cas;Departs;Arrets;Securites\n";
    // Toutes les traces de six événements. Oracle indépendant par suffixe.
    constexpr std::array<P,7> symboles{P::purge_libre,P::pression,P::maintien,
      P::liberation,P::usb,P::ambigu,P::defaut};
    unsigned lancements=0,arrets=0,fautes=0;
    for(unsigned n=0;n<117649;++n){
        Banc b;
        unsigned x=n;
        std::array<P,6> trace{};
        bool actif=false,bloque=false;
        for(unsigned j=0;j<6;++j){
            P p=trace[j]=symboles[x%7];x/=7;
            auto a=b.envoyer(p,j*2100000);
            if(bloque)assert(a==nul);
            if(a==Action::lancer){
                assert(!actif && j>=3 && p==P::liberation &&
                       trace[j-1]==P::maintien && trace[j-2]==P::pression);
                // Une purge est obligatoire depuis la dernière cause USB.
                bool libre=false;
                for(unsigned i=0;i<j-2;++i){
                    if(trace[i]==P::purge_libre)libre=true;
                    if(trace[i]==P::usb)libre=false;
                }
                assert(libre);
                actif=true;++lancements;
            }
            if(a==Action::couper){assert(actif && p==P::maintien);actif=false;++arrets;}
            if(a==Action::securite){bloque=true;++fautes;}
        }
    }
    assert(lancements && arrets && fautes);
    std::cout<<"Sequences;117649;"<<lancements<<';'<<arrets<<';'<<fautes<<'\n';
    for(unsigned d : {1999999u,2000000u,2000001u,7999999u,8000000u,8000001u}){
        Banc b;b.initialiser();
        auto a=b.envoyer(P::maintien,100000+d);
        auto r=b.envoyer(P::liberation,100001+d);
        bool attendu=d>=2000000 && d<8000000;
        assert((a==nul)==attendu && (r==Action::lancer)==(attendu && d<7999999));
        std::cout<<"Duree_"<<d<<";1;"<<(r==Action::lancer)<<";0;"<<(a==Action::securite || r==Action::securite)<<'\n';
    }
    for(unsigned i=0;i<5;i++){
        Banc b;b.initialiser();
        assert(b.envoyer(P::maintien,2100000)==nul);
        Evenement e{2200000,1,4,P::liberation};
        if(i==0)e.session=2;
        if(i==1)e.numero=3;
        if(i==2)e.numero=5;
        if(i==3)e.temps_us=2099999;
        if(i==4)e.temps_us=2100000;
        assert(b.g.traiter(e)==Action::securite);
        assert(b.envoyer(P::liberation,2300000)==nul);
    }
    std::cout<<"Caducite;5;0;0;5\n";
    Banc b;b.allumer();
    assert(b.envoyer(P::pression,2300000)==nul);
    assert(b.envoyer(P::liberation,2400000)==nul);
    assert(b.envoyer(P::pression,2500000)==nul);
    assert(b.envoyer(P::maintien,4500000)==Action::couper);
    assert(b.envoyer(P::liberation,4800000)==nul);
    assert(b.envoyer(P::usb,4900000)==nul);
    assert(b.envoyer(P::maintien,7000000)==nul);
    assert(b.g.etat()==EtatB1::desarme);
    std::cout<<"Cycle;1;1;1;0\n";
}
