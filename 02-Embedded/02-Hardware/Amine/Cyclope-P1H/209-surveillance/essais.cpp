#include "veille.hpp"
#include "../189-dates/dates.hpp"
#include <cassert>
#include <cmath>
#include <iostream>
#include <sstream>
#include <string>
using namespace cyclope;
using namespace cyclope::h168;
struct Banc {
    unsigned commandes=0,masques=0,activations=0,erreurs=0;
    bool valide=true;
    std::uint64_t t=0;
    bool isoler(){return true;}
    bool activer(unsigned n){
        assert(masques==(1u<<n)-1);masques|=1u<<n;++activations;return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur)commandes|=4;
        if(o==Ordre::couper_av)commandes|=2;
        if(o==Ordre::couper_io)commandes|=1;
        if(erreurs&bit(o))return false;
        if(o==Ordre::couper_coeur)masques&=3;
        if(o==Ordre::couper_av){if(!erreurs)assert(!(masques&4));masques&=5;}
        if(o==Ordre::couper_io){if(!erreurs)assert(!(masques&6));masques&=6;}
        return true;
    }
    bool rails_valides(){return valide;}
    auto temps_us(){return t;}
    bool executer(Etape e,Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        if(e==Etape::verifier_arm_bas_32ms)t+=32000;
        if(e==Etape::confirmer_gpio12_puis_38)t+=33000;
        if(e==Etape::attendre_reset_haut_20ms)t+=20000;
        return true;
    }
};
Lecture mesure(Banc& b,int sys){
    h165::Mesure a{802,7,true,true};
    const auto m=b.masques;
    return {b.t,sys,a,a,{m&1?2788:0,m&2?2784:0,m&4?1481:0},5,true};
}
template<class D> void video(D& d,Banc& b){
    for(b.t=0;b.t<=21000;b.t+=250)d.observer(b,mesure(b,3500),b.t==0);
    assert(d.etat()==Etat::pret && d.armer(b,b.t));
    assert(d.etat()==Etat::video && b.masques==7);
}
int main(){
    for(unsigned gap:{249u,250u,251u,500u,10000u}){
        Banc a,b;h189::Dates ancien;h209::Dates d;
        video(ancien,a);video(d,b);a.t+=gap;b.t+=gap;
        // Aucune donnée reçue. Le banc H189 n'a pas d'entrée périodique indépendante.
        d.surveiller(b);
        assert(a.masques==7 && ancien.etat()==Etat::video);
        assert(b.masques==(gap>250?0u:7u));
        if(gap>250)assert(d.erreur()==Erreur::horloge);
    }
    std::string line;
    std::getline(std::cin,line);
    std::cout<<"Cell_mOhm;Voc_V;Id;SYS_avant_mV;SYS_TX_mV;Avant_OK;TX_OK;Coupure;Reactivation\n";
    unsigned total=0;
    while(std::getline(std::cin,line)){
        for(auto& c:line)if(c==';')c=' ';
        std::istringstream in(line);
        unsigned cell,id;double voc,v,w;
        assert(in>>cell>>voc>>id>>v>>w);
        const int pre=std::lround(1000*v),tx=std::lround(1000*w);
        Banc b;h209::Dates d;video(d,b);
        auto acquisition=[&](int mv,bool demande=false){
            b.t+=100;d.surveiller(b);d.observer(b,mesure(b,mv),demande);
        };
        acquisition(pre);
        bool premier=d.etat()==Etat::video;
        assert(premier==(pre>=3205));
        acquisition(tx);
        bool second=d.etat()==Etat::video;
        assert(second==(premier && tx>=3205));
        if(!second){
            assert(d.erreur()==Erreur::source && !b.masques && b.commandes==7);
            for(unsigned i=0;i<20;++i)acquisition(3500,true);
            assert(!b.masques && d.etat()==Etat::defaut && b.activations==3);
        }
        std::cout<<cell<<';'<<voc<<';'<<id<<';'<<pre<<';'<<tx<<';'<<premier<<';'<<second
                 <<';'<<(b.commandes==7)<<';'<<(b.activations>3)<<'\n';
        ++total;
    }
    assert(total==720);
}
