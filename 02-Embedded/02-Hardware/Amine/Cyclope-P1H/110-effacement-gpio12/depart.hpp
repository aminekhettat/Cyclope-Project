#pragma once
#include "../105-autorisation-video/coupure.hpp"
namespace cyclope {
// Banc H110. Portes logicielles de capture et SCCB fermées pendant tout le démarrage.
// L'appelant ne délivre un jeton neuf qu'après vérification d'une extinction complète.
enum class Etape : unsigned {
    repos, coeur_stable_5ms, liberer_gpio12, attendre_effacement_inactif,
    verifier_00, demander_pwdn_bas, premier_front, verifier_10,
    verifier_pwdn_bas, lancer_xclk, attendre_pwdn_1ms_et_xclk_2ms,
    verifier_10_avant_front, second_front, verifier_11,
    attendre_reset_haut_20ms, confirmer_11, nombre
};
struct Depart {
    bool pret;
    Etape cause;
    BilanCoupure coupure;
};
template<class Carte>
Depart demarrer(Carte& c, bool& jeton) {
    const bool valide=jeton;
    jeton=false;
    for (unsigned i=0;i<static_cast<unsigned>(Etape::nombre);++i) {
        auto e=static_cast<Etape>(i);
        if (!valide || !c.rails_valides() || !c.executer(e) || !c.rails_valides())
            return {false,e,couper_video(c,true)};
    }
    return {true,Etape::nombre,{0,false}};
}
}
