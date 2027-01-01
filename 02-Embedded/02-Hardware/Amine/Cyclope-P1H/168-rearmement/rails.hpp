#pragma once
#include "../113-temporisation/depart.hpp"
#include <array>
#include "../165-adc/intervalle.hpp"
#include <cstdint>

namespace cyclope::h168 {
// Adaptateur de banc. Les limites s'appliquent aux mesures corrigées en mV.
// Le banc doit fournir les trois mesures différentielles aval et leurs erreurs.
enum class Etat : unsigned { repos, amont, io, analogique, coeur, pret, video, defaut };
enum class Erreur { aucune, horloge, sonde, source, sortie, premature, delai, autorisation };
struct Lecture {
    std::uint64_t t_us;
    int sys;
    h165::Mesure al1, al2;
    std::array<int,3> aval;
    int erreur_mv;
    bool valide;
};
struct Rails {
    Etat etat=Etat::repos;
    Erreur erreur=Erreur::aucune;
    BilanCoupure arret{};
    std::uint64_t debut=0, dernier=0, stable=0;
    bool confirme=false;
    static constexpr int minima[3]={2700,2600,1425};
    static constexpr int maxima[3]={3000,3000,1575};

    template<class Banc> void faute(Banc& b, Erreur e) {
        etat=Etat::defaut;
        erreur=e;
        arret=couper_video(b,true);
    }
    // Appel périodique indépendant de la réception des données.
    template<class Banc> void surveiller(Banc& b,std::uint64_t t) {
        if(etat!=Etat::repos && etat!=Etat::defaut && (t<dernier || t-dernier>250))
            faute(b,Erreur::horloge);
    }
    template<class Banc> bool eteindre(Banc& b) {
        if(etat!=Etat::video) return false;
        arret=couper_video(b,false);
        if(!arret.fin_confirmee){
            etat=Etat::defaut;erreur=Erreur::autorisation;return false;
        }
        etat=Etat::repos;confirme=false;
        return true;
    }
    template<class Banc> void observer(Banc& b, const Lecture& v, bool ordre=false) {
        if(etat==Etat::defaut) return;
        const auto t=v.t_us;
        if(etat==Etat::repos){
            if(!ordre) return;
            if(!b.isoler()) return faute(b,Erreur::autorisation);
            etat=Etat::amont;
            debut=t;
        } else if(t<=dernier || t-dernier>250) return faute(b,Erreur::horloge);
        dernier=t;
        if(!v.valide || v.erreur_mv<0 || v.erreur_mv>50) return faute(b,Erreur::sonde);
        const int e=v.erreur_mv;
        auto plage=[e](int x,int lo,int hi){return x>=lo+e && x<=hi-e;};
        if(!plage(v.sys,3200,5500) || h165::amont(v.al1)!=h165::Verdict::compatible || h165::amont(v.al2)!=h165::Verdict::compatible)
            return faute(b,Erreur::source);
        const unsigned n=etat>=Etat::pret ? 3 : unsigned(etat)-1;
        bool bon=true;
        for(unsigned i=0;i<3;i++){
            int x=v.aval[i];
            if(x< -e || x>maxima[i]-e) return faute(b,Erreur::sortie);
            if(i>=n){
                if(x>100-e) return faute(b,Erreur::premature);
            } else if(!plage(x,minima[i],maxima[i])){
                if(i+1<n || confirme || etat>=Etat::pret) return faute(b,Erreur::sortie);
                bon=false;
            }
        }
        if(etat>=Etat::pret) return;
        auto age=t-debut;
        if(age>10000 || (n && !confirme && age>=5000)) return faute(b,Erreur::delai);
        if(!bon) return;
        if(!confirme){stable=t;confirme=true;}
        // Stabilité vérifiée sur plusieurs relevés, jamais sur une seule lecture.
        if(t-stable<(n==3?5000u:500u) || (n>0 && n<3 && age<6000)) return;
        if(n==3){etat=Etat::pret;return;}
        if(!b.activer(n)) return faute(b,Erreur::autorisation);
        etat=Etat(unsigned(etat)+1);
        debut=t;
        confirme=false;
    }
    // Pendant H113, le banc assure la surveillance indépendante via rails_valides().
    template<class Banc> bool armer(Banc& b,std::uint64_t t) {
        if(etat!=Etat::pret) return false;
        if(t<dernier || t-dernier>250){faute(b,Erreur::horloge);return false;}
        bool jeton=true;
        const auto r=demarrer(b,jeton);
        if(!r.pret){
            arret=r.coupure;etat=Etat::defaut;erreur=Erreur::autorisation;return false;
        }
        dernier=b.temps_us();
        if(dernier<t || dernier-t<57000 || !b.rails_valides()){
            faute(b,Erreur::autorisation);return false;
        }
        etat=Etat::video;
        return true;
    }
};
}
