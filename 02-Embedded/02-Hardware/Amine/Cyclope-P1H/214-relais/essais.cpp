#include "relais.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h212;
struct Materiel {
    T t=0,limite=0;
    unsigned sorties=0,coupures=0;
    T temps_us()const{return t;}
    bool isoler(){return true;}
    bool activer(unsigned i){assert(sorties==i);++sorties;return true;}
    Mesure mesure(){return {limite && t>limite?limite:t,true};}
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur || o==Ordre::couper_av || o==Ordre::couper_io){
            ++coupures;--sorties;
        }
        return true;
    }
    template<class F> bool pendant(Etape e,Mesures& m,F f){
        m={2000,1000,100000,33000,32000,22000};
        T d=h210::minimum(e);
        if(e==Etape::repos_arm_bas)d=2000;
        if(e==Etape::impulsion_1us)d=1;
        if(e==Etape::verifier_arm_bas_32ms)d=32000;
        if(e==Etape::confirmer_gpio12_puis_38)d=33000;
        while(d){T delta=d<100?d:100;t+=delta;d-=delta;if(!f())return false;}
        return true;
    }
};
using Banc=h210::Attente<Suivi<Materiel>>;
template<bool nouveau> bool test(T age,T silence,bool lecture){
    Banc b;
    std::conditional_t<nouveau,h214::Dates,h209::Dates> s;
    h165::Mesure adc{802,7,true,true};
    auto lire=[&](){
        unsigned n=b.sorties;
        s.observer(b,{b.t,3500,adc,adc,{n>=1?2788:0,n>=2?2784:0,n>=3?1481:0},5,true},b.t==0);
    };
    for(b.t=0;b.t<=21000;b.t+=250)lire();
    assert(s.etat()==h168::Etat::pret);
    b.limite=b.t+94001-age;
    if constexpr(nouveau){assert(s.armer(b));}
    else {b.suivi=Continuite(21000);assert(s.armer(b,b.t));}
    assert(b.t==b.limite+age && b.suivi.date()==b.limite);
    b.t+=silence;
    if(lecture)lire();else s.surveiller(b);
    if(s.etat()==h168::Etat::defaut){
        assert(!b.sorties && b.coupures==3 && s.erreur()==h168::Erreur::horloge);
        return false;
    }
    assert(s.etat()==h168::Etat::video && b.sorties==3 && !b.coupures);
    return true;
}
int main(){
    std::cout<<"Age_us;Silence_us;Lecture;Avant;Apres;Attendu\n";
    unsigned faux=0,total=0;
    for(T age:{0,1,50,100,150,200,249,250})
    for(T delai=1;delai<=300;delai++)for(bool lecture:{false,true}){
        bool a=test<false>(age,delai,lecture),b=test<true>(age,delai,lecture);
        bool attendu=age+delai<=250;
        assert(b==attendu && a==(delai<=250));
        faux+=a&&!attendu;++total;
        std::cout<<age<<';'<<delai<<';'<<lecture<<';'<<a<<';'<<b<<';'<<attendu<<'\n';
    }
    std::cerr<<total<<" essais, "<<faux<<" autorisations indues avant correction\n";
}
