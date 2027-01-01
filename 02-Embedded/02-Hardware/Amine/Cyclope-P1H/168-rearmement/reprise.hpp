#pragma once
#include "geste.hpp"
#include "../165-adc/intervalle.hpp"
#include "rails.hpp"
namespace cyclope::h168 {
// Adaptateur de banc. Un redémarrage invalide la génération précédente.
struct Echantillon {
    std::uint64_t session, date;
    int sys_mv;
    h165::Mesure io, av;
    std::array<int,3> aval_mv;
    int erreur_sys_aval;
    bool aval_qualifie;
};
class Reprise {
    Geste geste;
    Rails rails;
    const std::uint64_t session;
    bool initialise=false, demande=false;
    template<class Banc> void arret(Banc& b){
        if(rails.etat!=Etat::defaut)rails.faute(b,Erreur::autorisation);
    }
public:
    explicit Reprise(std::uint64_t generation):geste(generation),session(generation){}
    auto etat() const {return rails.etat;}
    auto erreurs_coupure() const {return rails.arret.erreurs;}
    template<class Banc> void reset(Banc& b){
        if(initialise || !session){arret(b);return;}
        initialise=true;
        // Chemin de secours sans attente de trame ni dépendance au bus SCCB.
        rails.arret=couper_video(b,true);
        const bool isole=b.isoler();
        if(rails.arret.erreurs!=panne_initiale || !isole){
            rails.etat=Etat::defaut;
            rails.erreur=Erreur::autorisation;
        }
    }
    template<class Banc> void evenement(Banc& b,Evenement e){
        if(!initialise || etat()==Etat::defaut)return;
        switch(geste.traiter(e)){
        case Action::lancer:
            if(etat()!=Etat::repos || demande){arret(b);return;}
            demande=true;
            date_ordre=e.temps_us;
            return;
        case Action::couper:
            demande=false;
            if(!rails.eteindre(b))arret(b);
            return;
        case Action::securite: arret(b);return;
        default:return;
        }
    }
    template<class Banc> void verifier(Banc& b,std::uint64_t t){
        if(geste.temps(t)==Action::securite ||
           (demande && (t<date_ordre || t-date_ordre>250)))arret(b);
        rails.surveiller(b,t);
    }
    template<class Banc> void lecture(Banc& b,const Echantillon& v,std::uint64_t maintenant){
        verifier(b,maintenant);
        if(!initialise || etat()==Etat::defaut ||
           (!demande && etat()==Etat::repos))return;
        if(v.session!=session || v.date>maintenant || maintenant-v.date>250 ||
           (demande && v.date<date_ordre)){arret(b);return;}
        auto commande=demande;
        demande=false;
        rails.observer(b,{v.date,v.sys_mv,v.io,v.av,v.aval_mv,
                            v.erreur_sys_aval,v.aval_qualifie},commande);
    }
    template<class Banc> bool armer(Banc& b,std::uint64_t t){
        verifier(b,t);
        return initialise && rails.armer(b,t);
    }
private:
    std::uint64_t date_ordre=0;
};
}
