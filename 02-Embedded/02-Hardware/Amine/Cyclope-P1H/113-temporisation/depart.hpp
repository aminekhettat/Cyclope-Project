#pragma once
#include "../105-autorisation-video/coupure.hpp"
namespace cyclope {
// Banc uniquement. La HAL doit appliquer la forme d'onde bornée matériellement.
// Une durée constatée après coup peut uniquement invalider le résultat.
enum class Etape : unsigned {
    repos, repos_arm_bas, coeur_stable_5ms, verifier_00, demander_pwdn_bas,
    impulsion_1us, verifier_10, verifier_pwdn_bas, lancer_xclk,
    attendre_pwdn_1ms_et_xclk_2ms, verifier_arm_bas_32ms, verifier_10_avant_confirmation,
    confirmer_gpio12_puis_38, verifier_11, attendre_reset_haut_20ms,
    confirmer_11, nombre
};
struct Mesures {
    unsigned decharge_us=0, impulsion_ns=0, decalage_ns=0, maintien_us=0, bas_us=0, reset_us=0;
    bool valides(Etape e) const {
        switch(e){
        case Etape::repos_arm_bas:return decharge_us>=2000;
        case Etape::verifier_arm_bas_32ms:return bas_us>=32000;
        case Etape::impulsion_1us:return impulsion_ns>=500 && impulsion_ns<=1500;
        case Etape::confirmer_gpio12_puis_38:
            return decalage_ns>=50000 && decalage_ns<=200000 && maintien_us>=31000 && maintien_us<=35000 && reset_us>=12000 && reset_us<=28100;
        default:return true;
        }
    }
};
struct Depart { bool pret; Etape cause; BilanCoupure coupure; };
template<class Carte>
Depart demarrer(Carte& c, bool& jeton) {
    const bool valide=jeton;
    jeton=false;
    for (unsigned i=0;i<static_cast<unsigned>(Etape::nombre);++i) {
        auto e=static_cast<Etape>(i);
        Mesures m{};
        if (!valide || !c.rails_valides() || !c.executer(e,m) || !m.valides(e) || !c.rails_valides())
            return {false,e,couper_video(c,true)};
    }
    return {true,Etape::nombre,{0,false}};
}
}
