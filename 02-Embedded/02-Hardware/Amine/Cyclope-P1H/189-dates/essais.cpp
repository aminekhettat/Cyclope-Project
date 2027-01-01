#include <type_traits>
#include "dates.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h168;
using namespace cyclope::h189;
using T=std::uint64_t;
struct Banc {
    T t=0,delai[3]{},dates[3]{};
    unsigned n=0,coupures=0;
    bool isoler(){return true;}
    bool activer(unsigned i){
        assert(i==n && i<3);t+=delai[i];dates[n++]=t;return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur || o==Ordre::couper_av || o==Ordre::couper_io)++coupures;
        return true;
    }
    bool rails_valides(){return true;}
    T temps_us(){return t;}
};
Lecture lire(T t,unsigned n){
    h165::Mesure adc{802,7,true,true};
    Aval a{n>=1?2788:0,n>=2?2784:0,n>=3?1481:0};
    return {t,3500,adc,adc,a.marche(),5,true};
}
template<class S> Banc essai(T d0,T d1,T d2){
    S s;Banc b;b.delai[0]=d0;b.delai[1]=d1;b.delai[2]=d2;
    for(T t=0;t<=21000;t+=250){
        b.t=t;s.observer(b,lire(t,b.n),t==0);
    }
    if constexpr(std::is_same_v<S,Dates>)assert(s.etat()==Etat::pret);
    else assert(s.etat==Etat::pret);
    assert(b.n==3 && !b.coupures);
    return b;
}
int main(){
    std::cout<<"Retard_IO_us;Retard_AV_us;Retard_DV_us;H168_IO_AV;H168_AV_DV;H189_IO_AV;H189_AV_DV\n";
    unsigned courts=0;
    for(T i=0;i<250;i+=25)for(T j=0;j<250;j+=25)for(T k=0;k<250;k+=25){
        auto a=essai<Rails>(i,j,k);auto b=essai<Dates>(i,j,k);
        T x=a.dates[1]-a.dates[0],y=a.dates[2]-a.dates[1];
        T u=b.dates[1]-b.dates[0],v=b.dates[2]-b.dates[1];
        assert(x==6000+j-i && y==6000+k-j);
        assert(u>=6000 && v>=6000);
        courts+=(x<6000 || y<6000);
        std::cout<<i<<';'<<j<<';'<<k<<';'<<x<<';'<<y<<';'<<u<<';'<<v<<'\n';
    }
    assert(courts==780);
    // Fautes de datation, dont une conversion antérieure à l'activation physique.
    for(unsigned cas=0;cas<5;++cas){
        Dates d;Banc b;b.delai[0]=cas==0?251:100;
        for(T t:{0,250,500}){b.t=t;d.observer(b,lire(t,b.n),t==0);}
        if(cas){
            T t=cas==1?550:cas==2?600:cas==3?751:700;
            b.t=cas==4?699:750;
            d.observer(b,lire(t,1));
        }
        assert(d.etat()==Etat::defaut && d.erreur()==Erreur::horloge && b.coupures==3);
        b.t=900;d.observer(b,lire(900,0),true);
        assert(b.n==1 && b.coupures==3);
    }
    // Ne jamais prendre la tension IO pour celle du cœur à l'arrêt.
    for(int io:{0,2800})for(int av:{0,2800})for(int dv:{0,1500}){
        Aval a{io,av,dv};
        for(unsigned v=0;v<3;++v){
            h172::Confirmation c(1,0,v);
            h172::Issue r{};
            for(T t:{250,500,750})r=c.observer({1,t,t,a.arret(),5,true,false});
            assert((r==h172::Issue::confirme)==(!dv && (v<1 || !av) && (v<2 || !io)));
        }
    }
    std::cerr<<courts<<" cas courts avant correction, 0 après, 5 défauts et 24 contrôles de voies\n";
}
