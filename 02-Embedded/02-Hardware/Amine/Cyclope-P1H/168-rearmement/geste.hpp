#pragma once
#include <cstdint>
namespace cyclope::h168 {
// Événements de banc qualifiés. Le drapeau long du PMIC seul ne suffit pas.
enum class Preuve { purge_libre, pression, maintien, liberation, usb, ambigu, defaut };
enum class EtatB1 { desarme, libre, appuye, long_confirme, actif, actif_appuye, bloque };
enum class Action { rien, lancer, couper, securite };
struct Evenement {
    std::uint64_t temps_us, session, numero;
    Preuve preuve;
};
class Geste {
    EtatB1 etat_=EtatB1::desarme;
    std::uint64_t session_,date_evenement=0,numero_=0,dernier_=0,debut_=0;
    bool nouveau=true;
    Action bloquer(){
        etat_=EtatB1::bloque;
        return Action::securite;
    }
public:
    explicit Geste(std::uint64_t session):session_(session){}
    EtatB1 etat() const {return etat_;}
    Action temps(std::uint64_t t){
        if(etat_==EtatB1::bloque)return Action::rien;
        if(!nouveau && t<dernier_)return bloquer();
        nouveau=false;
        dernier_=t;
        if((etat_==EtatB1::appuye || etat_==EtatB1::long_confirme || etat_==EtatB1::actif_appuye)
           && t-debut_>=8000000)return bloquer();
        return Action::rien;
    }
    Action traiter(Evenement e){
        if(etat_==EtatB1::bloque)return Action::rien;
        if((numero_ && e.temps_us<=date_evenement) || temps(e.temps_us)==Action::securite || !session_ ||
           e.session!=session_ || !e.numero || e.numero!=numero_+1)return bloquer();
        numero_=e.numero;date_evenement=e.temps_us;
        switch(e.preuve){
        case Preuve::usb:
            if(etat_!=EtatB1::actif && etat_!=EtatB1::actif_appuye)etat_=EtatB1::desarme;
            return Action::rien;
        case Preuve::purge_libre:
            if(etat_!=EtatB1::desarme)return bloquer();
            etat_=EtatB1::libre;
            return Action::rien;
        case Preuve::pression:
            if(etat_==EtatB1::actif){debut_=e.temps_us;etat_=EtatB1::actif_appuye;return Action::rien;}
            if(etat_==EtatB1::desarme)return Action::rien;
            if(etat_!=EtatB1::libre)return bloquer();
            debut_=e.temps_us;
            etat_=EtatB1::appuye;
            return Action::rien;
        case Preuve::maintien:
            if(etat_==EtatB1::actif_appuye && e.temps_us-debut_>=2000000){
                etat_=EtatB1::desarme;
                return Action::couper;
            }
            if(etat_==EtatB1::desarme)return Action::rien;
            if(etat_!=EtatB1::appuye || e.temps_us-debut_<2000000)return bloquer();
            etat_=EtatB1::long_confirme;
            return Action::rien;
        case Preuve::liberation:
            if(etat_==EtatB1::actif_appuye){etat_=EtatB1::actif;return Action::rien;}
            if(etat_==EtatB1::long_confirme){
                etat_=EtatB1::actif;
                return Action::lancer;
            }
            if(etat_==EtatB1::appuye)etat_=EtatB1::libre;
            return Action::rien;
        default:return bloquer();
        }
    }
};
}
