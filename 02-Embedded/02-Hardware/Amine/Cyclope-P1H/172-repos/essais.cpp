#include "repos.hpp"
#include <cassert>
#include <cmath>
#include <cstdio>
using namespace cyclope;
using namespace cyclope::h172;
struct Banc {
    unsigned pas=250, voie=3, masque=0, erreur=99;
    int polarisation=5;
    Temps t=20000;
    bool lente=false, injection=false;
    std::array<Temps,3> debut{};
    Temps temps()const{return t;}
    bool rails_valides()const{return true;}
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur || o==Ordre::couper_av || o==Ordre::couper_io){
            voie=o==Ordre::couper_coeur?0:(o==Ordre::couper_av?1:2);
            assert(masque==(1u<<voie)-1);
            masque|=1u<<voie;
            debut[voie]=t;
        }
        return true;
    }
    bool lire(Mesure& m){
        t+=pas;
        m={7,t,t,{},5,true,false};
        for(unsigned i=0;i<3;i++){
            // Modèle RC de H171 sans courant de repos, volontairement conservateur.
            const double tau=(i==0?120.:(lente?300.:150.))*((i==2?1.6:1.1)+(lente?1:0));
            const double v=(i==0?1575.:2884.)*std::exp(-double(t-debut[i])/tau);
            m.mv[i]=debut[i]?int(std::ceil(v))+polarisation:(i?2800:1500);
            if(i==erreur)m.mv[i]=110;
        }
        if(injection && voie==2)m.mv[0]=110;
        return true;
    }
};
static Mesure point(Temps t){return {7,t,t,{95,95,95},5,true,false};}
int main(){
    std::puts("C_lente;Pas_us;Biais_mV;DV_us;AV_us;IO_us;Total_us");
    for(bool lent:{false,true})for(unsigned p:{25,50,100,125,200,250})
    for(int e:{-5,0,5}){
        Banc b;
        b.lente=lent;b.pas=p;b.polarisation=e;
        Adaptateur<Banc> a{b,7};
        auto r=couper_video(a,false);
        assert(!r.erreurs && r.fin_confirmee && b.masque==7);
        std::printf("%d;%u;%d;%llu;%llu;%llu;%llu\n",lent,p,e,
           (unsigned long long)(b.debut[1]-b.debut[0]),(unsigned long long)(b.debut[2]-b.debut[1]),
           (unsigned long long)(b.t-b.debut[2]),(unsigned long long)(b.t-b.debut[0]));
    }
    for(unsigned i=0;i<3;i++)for(bool panne:{true,false}){
        Banc b;b.erreur=i;
        Adaptateur<Banc> a{b,7};
        auto r=couper_video(a,panne);
        assert(!r.fin_confirmee && b.masque==7 && b.t<=32000);
        assert(r.erreurs & bit(i==0?Ordre::mesurer_coeur:(i==1?Ordre::mesurer_av:Ordre::mesurer_io)));
    }
    Banc b;b.injection=true;
    Adaptateur<Banc> a{b,7};
    auto r=couper_video(a,false);
    assert(!r.fin_confirmee && r.erreurs==bit(Ordre::mesurer_io));
    for(unsigned i=0;i<14;i++){
        Confirmation c(7,1000,2);
        assert(c.observer(point(1250))==Issue::attente);
        Mesure m=point(1500);
        switch(i){
            case 0:m.acquisition=1250;break;
            case 1:m.session=6;break;
            case 2:m.reception=1499;break;
            case 3:m.reception=1751;break;
            case 4:m.qualifiee=false;break;
            case 5:m.erreur_mv=-1;break;
            case 6:m.erreur_mv=6;break;
            case 7:m.alerte=true;break;
            case 8:m.mv[0]=-6;break;
            case 9:m.mv[1]=96;break;
            case 10:m.mv[2]=96;break;
            case 11:m=point(1501);break;
            case 12:m=point(900);break;
            case 13:m=point(1000);break;
        }
        auto x=c.observer(m);
        assert(x!=Issue::attente && x!=Issue::confirme && c.observer(point(1750))==x);
    }
    // Délais à la frontière, acquisition périmée au départ et débordement.
    Confirmation limite(7,0,0);
    for(unsigned t=250;t<=4000;t+=250){
        auto m=point(t);
        if(t<3500)m.mv[0]=96;
        assert(limite.observer(m)==(t==4000?Issue::confirme:Issue::attente));
    }
    Confirmation tard(7,0,0);
    for(unsigned t=250;t<=4000;t+=250){
        auto m=point(t);m.mv[0]=96;
        assert(tard.observer(m)==Issue::attente);
    }
    assert(tard.observer(point(4001))==Issue::delai);
    Confirmation perime(7,1000,0);
    assert(perime.observer(point(1000))==Issue::horloge);
    Confirmation boule(7,UINT64_MAX-30,0);
    assert(boule.observer(point(5))==Issue::horloge);
    Banc secours;
    Adaptateur<Banc> asec{secours,7};
    auto sec=couper_video(asec,true);
    assert(sec.erreurs==panne_initiale && !sec.fin_confirmee && secours.masque==7);
}
