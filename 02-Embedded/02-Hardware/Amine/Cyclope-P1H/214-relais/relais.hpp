#pragma once
#include "../212-continuite/continuite.hpp"
#include "../168-rearmement/rails.hpp"
#include "../172-repos/repos.hpp"
namespace cyclope::h214 {
// Banc hôte uniquement. Lecture différentielle dans l'ordre explicite des broches.
struct Aval {
    int j14_io, j21_analogique, j15_coeur;
    constexpr std::array<int,3> marche() const{return {j14_io,j21_analogique,j15_coeur};}
    constexpr std::array<int,3> arret() const{return {j15_coeur,j21_analogique,j14_io};}
};
class Dates {
    h168::Rails rails;
    std::uint64_t horloge=0;
public:
    auto etat() const{return rails.etat;}
    auto erreur() const{return rails.erreur;}
    template<class Banc> void surveiller(Banc& b){
        const auto t=b.temps_us();
        if(t<horloge && etat()!=h168::Etat::repos && etat()!=h168::Etat::defaut)
            rails.faute(b,h168::Erreur::horloge);
        else rails.surveiller(b,t);
        horloge=t;
    }
    template<class Banc> bool armer(Banc& b){
        if(etat()!=h168::Etat::pret)return false;
        const auto debut=b.temps_us();
        if(debut<horloge){rails.faute(b,h168::Erreur::horloge);return false;}
        b.suivi=h212::Continuite(rails.dernier);
        if(!rails.armer(b,debut))return false;
        const auto fin=b.temps_us(),date=b.suivi.date();
        if(fin<debut || date<debut || date>fin || fin-date>250){
            rails.faute(b,h168::Erreur::horloge);return false;
        }
        rails.dernier=date;
        horloge=fin;
        return true;
    }
    template<class Banc> bool eteindre(Banc& b){return rails.eteindre(b);}
    template<class Banc> void observer(Banc& b,const h168::Lecture& v,bool demande=false){
        using namespace h168;
        const Etat avant=etat();
        if(avant==Etat::defaut || (avant==Etat::repos && !demande))return;
        const auto maintenant=b.temps_us();
        if(maintenant<horloge || maintenant<v.t_us || maintenant-v.t_us>250 ||
           (avant!=Etat::repos && (v.t_us<=rails.debut || maintenant<rails.dernier ||
                                  maintenant-rails.dernier>250))){
            rails.faute(b,Erreur::horloge);return;
        }
        rails.observer(b,v,demande);
        if(etat()==Etat::defaut)return;
        const auto fin=b.temps_us();
        if(fin<maintenant || fin-v.t_us>250){
            rails.faute(b,Erreur::horloge);return;
        }
        // Le dernier échantillon avant l'ordre ne date pas la commutation.
        if(avant!=etat() && etat()>=Etat::io && etat()<=Etat::coeur)rails.debut=fin;
        horloge=fin;
    }
};
}
