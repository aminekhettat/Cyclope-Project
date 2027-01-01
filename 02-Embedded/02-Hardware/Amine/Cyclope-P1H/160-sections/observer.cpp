// Tests ponctuels du contrat H157 sur entrées simulées.
// Chaque ligne repart d'un état imposé. SYS=3,6 V est une hypothèse indépendante.
#include "../157-camera/rails.hpp"
#include <iostream>
#include <cmath>
#include <sstream>
#include <algorithm>
#include <cassert>
using namespace cyclope;
using namespace cyclope::h157;
struct Banc {
    unsigned coupes=0;
    bool isoler(){return true;}
    bool activer(unsigned){return true;}
    bool appliquer(Ordre o){if(o==Ordre::couper_coeur || o==Ordre::couper_av || o==Ordre::couper_io)++coupes;return true;}
    bool rails_valides(){return true;}
};
int main(){
    std::string line;
    std::getline(std::cin,line);
    unsigned count=0;
    std::cout<<"Cas;Point;AL1_est_mV;AL2_est_mV;Amont_seul;Erreur_H157;Coupures\n";
    while(std::getline(std::cin,line)){
        std::replace(line.begin(),line.end(),';',' ');
        std::istringstream s(line);
        std::string cas,point;
        unsigned t;
        double io,av,dv,ai,aa;
        assert(s>>cas>>point>>t>>io>>av>>dv>>ai>>aa);
        if(point=="dvoff" || point=="avoff" || point=="repos")continue;
        auto mv=[](double x){return int(std::round(x*1000));};
        Lecture v{t,3600,mv(2*ai),mv(2*aa),{mv(io),mv(av),mv(dv)},5,true};
        Rails r;
        Banc b;
        r.etat=point=="avant"?Etat::repos:point=="io"?Etat::io:point=="av"?Etat::analogique:
               point=="pret"?Etat::coeur:Etat::video;
        r.debut=point=="io"?3000:point=="av"?9000:15000;
        r.dernier=t-100;
        // Dans les fenêtres de démarrage, vérifier la réaction à une première
        // mesure tardive manquante ou à une tension déjà confirmée.
        r.confirme=(point!="avant" && cas!="couvert" && cas!="ouvert");
        r.stable=t-500;
        bool amont=v.al1>=2721 && v.al1<=2879 && v.al2>=2721 && v.al2<=2879;
        r.observer(b,v,point=="avant");
        if(!amont)assert(r.erreur==Erreur::source);
        if(cas=="cnormal")assert(amont && r.erreur==Erreur::aucune);
        if(cas=="couvert" && point=="io")assert(amont && r.erreur==Erreur::delai);
        if(cas[0]=='c' && point=="tard" && cas!="cnormal")assert(amont && r.erreur==Erreur::sortie);
        if(r.erreur!=Erreur::aucune){
            assert(r.etat==Etat::defaut && b.coupes==3);
            r.observer(b,{t+100,3600,2800,2800,{0,0,0},5,true},true);
            assert(r.etat==Etat::defaut && b.coupes==3);
        }
        std::cout<<cas<<';'<<point<<';'<<v.al1<<';'<<v.al2<<';'<<amont<<';'<<int(r.erreur)<<';'<<b.coupes<<'\n';
        ++count;
    }
    assert(count==96);
}
