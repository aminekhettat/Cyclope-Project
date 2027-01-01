#pragma once
#include "../105-autorisation-video/coupure.hpp"
#include <array>
namespace cyclope::h172 {
// Banc H105. Ordre des tensions par indice DVDD, AVDD puis DOVDD.
// L'appelant reste responsable des échéances du pilote et de la mise en sécurité.
using Temps=std::uint64_t;
struct Mesure {
    Temps session, acquisition, reception;
    std::array<int,3> mv;
    int erreur_mv;
    bool qualifiee, alerte;
};
enum class Issue { attente, confirme, horloge, invalide, retour, delai };
class Confirmation {
    const Temps session, ordre;
    const unsigned voie;
    Temps precedente=0, debut=0, reception=0;
    bool stable=false, recue=false;
    Issue etat=Issue::attente;
public:
    Confirmation(Temps s, Temps t, unsigned v):session(s),ordre(t),voie(v){}
    Issue observer(const Mesure& m) {
        if(etat!=Issue::attente)return etat;
        if(!session || voie>=3 || m.session!=session || m.alerte ||
           !m.qualifiee || m.erreur_mv<0 || m.erreur_mv>5)
            return etat=Issue::invalide;
        if(m.acquisition<=ordre || m.reception<m.acquisition ||
           m.reception-m.acquisition>250 ||
           (recue && (m.acquisition<=precedente || m.reception<reception)) ||
           m.reception-(recue?reception:ordre)>250 ||
           m.acquisition-(recue?precedente:ordre)>250)
            return etat=Issue::horloge;
        if(m.reception-ordre>4000)return etat=Issue::delai;
        precedente=m.acquisition;
        reception=m.reception;
        recue=true;
        for(unsigned i=0;i<=voie;++i) {
            if(m.mv[i]<-m.erreur_mv)return etat=Issue::invalide;
            if(m.mv[i]>100-m.erreur_mv)
                return i<voie || stable ? (etat=Issue::retour) : Issue::attente;
        }
        if(!stable){stable=true;debut=m.acquisition;}
        if(m.acquisition-debut>=500)etat=Issue::confirme;
        return etat;
    }
};
// Confirmer chaque rail à partir de la fin de commande et relire ceux déjà coupés.
// lire() est bornée à 250 µs et signale aussi les alertes fugitives mémorisées.
template<class Banc> struct Adaptateur {
    Banc& b;
    const Temps session;
    bool rails_valides(){return b.rails_valides();}
    bool appliquer(Ordre o){
        if(o!=Ordre::mesurer_coeur && o!=Ordre::mesurer_av && o!=Ordre::mesurer_io)
            return b.appliquer(o);
        unsigned voie=o==Ordre::mesurer_coeur?0:(o==Ordre::mesurer_av?1:2);
        const Temps depart=b.temps();
        Confirmation c(session,depart,voie);
        for(unsigned i=0;i<4000;++i){
            if(b.temps()<depart || b.temps()-depart>=4000)return false;
            Mesure m{};
            if(!b.lire(m) || m.reception!=b.temps())return false;
            Issue r=c.observer(m);
            if(r!=Issue::attente)return r==Issue::confirme;
        }
        return false;
    }
};
}
