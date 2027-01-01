#pragma once
#include "../209-surveillance/veille.hpp"
namespace cyclope::h210 {
// Banc hôte. Durée minimale entière après chaque demande, sans créditer les
// délais des autres étapes. Ne prouve pas l'état électrique des broches.
constexpr unsigned minimum(Etape e){
    switch(e){
    case Etape::coeur_stable_5ms:return 5000;
    case Etape::attendre_pwdn_1ms_et_xclk_2ms:return 2000;
    case Etape::attendre_reset_haut_20ms:return 20000;
    default:return 0;
    }
}
template<class Base> struct Attente: Base {
    bool executer(Etape e,Mesures& m){
        auto debut=this->temps_us();
        if(!Base::executer(e,m))return false;
        auto fin=this->temps_us();
        return fin>=debut && fin-debut>=minimum(e);
    }
};
}
