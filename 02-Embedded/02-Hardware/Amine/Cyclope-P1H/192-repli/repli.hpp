#pragma once
#include "../172-repos/repos.hpp"
namespace cyclope::h192 {
// Adaptateur hôte H105. Bas exclusivement, une seule nouvelle écriture par rail.
// Utiliser une nouvelle instance pour chaque arrêt. Ne jamais effacer les erreurs H105.
template<class Banc> struct Repli {
    Banc& b;
    unsigned tentatives=0,non_confirme=0;
    bool rails_valides(){return b.rails_valides();}
    // Cette information est diagnostique. Elle ne modifie jamais BilanCoupure.
    bool repos_apres_defaut(){
        if(!tentatives)return false;
        using namespace h172;
        const auto debut=b.b.temps();
        Confirmation ensemble(b.session,debut,0);
        bool bas[3]{};
        for(unsigned j=0;j<4000;++j){
            if(b.b.temps()<debut || b.b.temps()-debut>=4000)return false;
            Mesure m{};
            if(!b.b.lire(m) || m.reception!=b.b.temps() ||
               m.erreur_mv<0 || m.erreur_mv>5)return false;
            int maximum=m.mv[0];
            for(unsigned i=0;i<3;i++){
                if(m.mv[i]<-m.erreur_mv)return false;
                if(m.mv[i]<=100-m.erreur_mv)bas[i]=true;
                else if(bas[i])return false;
                if(m.mv[i]>maximum)maximum=m.mv[i];
            }
            // Décharges possiblement simultanées. Vérifier la stabilité du maximum.
            m.mv[0]=maximum;
            auto r=ensemble.observer(m);
            if(r!=Issue::attente)return r==Issue::confirme;
        }
        return false;
    }
    bool appliquer(Ordre o){
        const bool ok=b.appliquer(o);
        if(ok)return true;
        Ordre bas;
        switch(o){
        case Ordre::couper_coeur:case Ordre::mesurer_coeur:bas=Ordre::couper_coeur;break;
        case Ordre::couper_av:case Ordre::mesurer_av:bas=Ordre::couper_av;break;
        case Ordre::couper_io:case Ordre::mesurer_io:bas=Ordre::couper_io;break;
        default:return false;
        }
        if(!(tentatives&bit(bas))){
            tentatives|=bit(bas);
            if(!b.appliquer(bas))non_confirme|=bit(bas);
        }
        return false;
    }
};
}
