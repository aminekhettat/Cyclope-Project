#include "../209-surveillance/veille.hpp"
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
// Même séquenceur H209. Seules les mesures changent après entrée en vidéo.
int main(){
    std::string line;
    std::getline(std::cin,line);
    std::cout<<"Id;Biais;SYS_mV;IO_mV;AV_mV;DV_mV;Video;Coupure;Reactivation\n";
    unsigned total=0;
    while(std::getline(std::cin,line)){
        for(auto& c:line)if(c==';')c=' ';
        std::istringstream in(line);
        unsigned id,cell,tx;
        double x,p,act,cl,sys,aldo,io,logic,av,dv,esp;
        std::string fab,bus;
        assert(in>>id>>fab>>cell>>tx>>x>>p>>act>>cl>>bus>>sys>>aldo>>io>>logic>>av>>dv>>esp);
        assert(id==total++ && aldo>3.016 && esp>3);
        for(int biais:{-1,0,1}){
            Banc b;h209::Dates d;video(d,b);
            b.t+=100;d.surveiller(b);
            auto v=mesure(b,std::lround(1000*sys));
            // Bornes entières de l'intervalle de mesure, quantification comprise.
            auto lu=[biais](double value)->int{
                double mv=value*1000;
                if(biais<0)return std::ceil(mv-5);
                if(biais>0)return std::floor(mv+5);
                return std::lround(mv);
            };
            v.aval={lu(io),lu(av),lu(dv)};
            d.observer(b,v,false);
            bool ok=d.etat()==Etat::video;
            assert(ok==(v.aval[0]>=2705 && v.aval[1]>=2605 && v.aval[2]>=1430 && v.sys>=3205));
            if(!ok){
                assert(d.erreur()==Erreur::sortie && !b.masques && b.commandes==7);
                for(unsigned j=0;j<20;++j){
                    b.t+=100;d.surveiller(b);d.observer(b,mesure(b,3500),true);
                }
                assert(!b.masques && d.etat()==Etat::defaut && b.activations==3);
            }
            std::cout<<id<<';'<<biais<<';'<<v.sys;
            for(int mv:v.aval)std::cout<<';'<<mv;
            std::cout<<';'<<ok<<';'<<(b.commandes==7)<<';'<<(b.activations>3)<<'\n';
        }
    }
    assert(total==576);
}
