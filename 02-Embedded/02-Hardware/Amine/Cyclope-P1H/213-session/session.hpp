#pragma once
#include "../168-rearmement/geste.hpp"
#include <array>
namespace cyclope::h213 {
using namespace h168;
using Mot=std::array<std::uint8_t,4>;
constexpr Mot repos{0x36,0xc9,0x59,0xa6},ouvert{0x69,0x96,0xa5,0x5a},faute{0x93,0x6c,0x3c,0xc3};
// Banc logique, indépendant du support. Aucun accès flash réel.
struct EtatLu {bool valide;Mot valeur;};
class Session {
    Geste geste;
    bool pret=false,actif=false;
public:
    Session(std::uint64_t id,EtatLu initial,bool isolement_et_repos):
        geste(id),pret(id && initial.valide && initial.valeur==repos && isolement_et_repos){}
    template<class Memoire> bool traiter(Evenement e,bool alimentation_ok,Memoire& m){
        if(!pret || actif)return false;
        auto a=geste.traiter(e);
        if(a==Action::securite)pret=false;
        if(a!=Action::lancer)return false;
        pret=false;
        if(!alimentation_ok || !m.enregistrer(ouvert))return false;
        auto r=m.lire();
        actif=r.valide && r.valeur==ouvert;
        return actif;
    }
    // À appeler après avoir commandé la coupure, jamais avant.
    template<class Memoire> bool fermer(bool sans_defaut,bool repos_confirme,Memoire& m){
        if(!actif)return false;
        actif=false;
        bool normal=sans_defaut && repos_confirme;
        if(!m.enregistrer(normal?repos:faute))return false;
        auto r=m.lire();
        return normal && r.valide && r.valeur==repos;
    }
};
}
