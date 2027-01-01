#pragma once
#include "../210-attentes/attente.hpp"
namespace cyclope::h212 {
using T=std::uint64_t;
struct Mesure { T date; bool conforme; };
// Un seul appelant. La conformité inclut les rails, SYS et la validité des sondes.
// Une valeur identique en cache ne constitue jamais une nouvelle acquisition.
class Continuite {
    T date_,appel_;
    bool sain_=true;
public:
    explicit Continuite(T derniere):date_(derniere),appel_(derniere){}
    bool verifier(T t,Mesure m){
        if(!sain_ || t<appel_ || t<date_ || t-date_>250 ||
           m.date<date_ || m.date>t || !m.conforme)return sain_=false;
        appel_=t;
        date_=m.date;
        return true;
    }
    T date()const{return date_;}
};
// La couche matérielle doit abandonner l'étape dès le premier refus.
template<class B> struct Suivi: B {
    Continuite suivi;
    explicit Suivi(T derniere=0):suivi(derniere){}
    bool rails_valides(){
        auto m=this->mesure();
        return suivi.verifier(this->temps_us(),m);
    }
    bool executer(Etape e,Mesures& m){
        return this->pendant(e,m,[this](){return rails_valides();});
    }
};
}
