#pragma once
#include "../168-rearmement/reprise.hpp"
namespace cyclope::h169 {
// Moniteur de banc. Chaque événement est sérialisé par l'horloge de test.
enum class Motif { aucun, horloge, perime, generation, mesure, amont, aval, alerte };
class Vigie {
    const std::uint64_t session;
    const unsigned limite;
    std::uint64_t instant=0,dernier=0;
    bool valide=false;
    Motif defaut=Motif::aucun;
    bool faute(Motif m){
        if(defaut==Motif::aucun)defaut=m;
        return false;
    }
    bool avancer(std::uint64_t t){
        if(defaut!=Motif::aucun)return false;
        if(t<instant)return faute(Motif::horloge);
        instant=t;
        if(valide && t-dernier>limite)return faute(Motif::perime);
        return true;
    }
public:
    Vigie(std::uint64_t generation,unsigned max_us):session(generation),limite(max_us){}
    Motif cause() const{return defaut;}
    bool alerte(){return faute(Motif::alerte);}
    bool autorise(std::uint64_t t){return avancer(t) && valide;}
    bool observer(const h168::Echantillon& v,std::uint64_t maintenant){
        if(!avancer(maintenant))return false;
        if(!session || v.session!=session)return faute(Motif::generation);
        if(!limite || limite>250 || v.date>maintenant ||
           (valide && v.date<=dernier))return faute(Motif::horloge);
        if(maintenant-v.date>limite)return faute(Motif::perime);
        const int e=v.erreur_sys_aval;
        if(!v.aval_qualifie || e<0 || e>50)return faute(Motif::mesure);
        if(v.sys_mv<3200+e || v.sys_mv>5500-e ||
           h165::amont(v.io)!=h165::Verdict::compatible ||
           h165::amont(v.av)!=h165::Verdict::compatible)return faute(Motif::amont);
        for(unsigned i=0;i<3;i++)
            if(v.aval_mv[i]<h168::Rails::minima[i]+e ||
               v.aval_mv[i]>h168::Rails::maxima[i]-e)return faute(Motif::aval);
        dernier=v.date;valide=true;
        return true;
    }
};
}
