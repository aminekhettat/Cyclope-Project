#include "../169-armement/vigie.hpp"
#include "../189-dates/dates.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h168;
using namespace cyclope::h189;
using T=std::uint64_t;
using P=Preuve;
struct Banc {
    T t=0,ordre[3]{},off[3]{},numero=0;
    unsigned masque=0,nb=0,arrets=0,lectures=0;
    int erreur_etape=-1,erreur_ordre=-1,rebond=-1;
    bool alerte=false,retard=false;
    Geste touche{1};
    h169::Vigie vigie{1,250};
    Action bouton(P p,T dt){t+=dt;return touche.traiter({t,1,++numero,p});}
    T temps_us(){return t;}
    T temps(){return t;}
    bool isoler(){return !masque;}
    bool activer(unsigned i){
        assert(i==nb && masque==(1u<<i)-1);
        t+=(2-i)*40;
        ordre[i]=t;masque|=1u<<i;++nb;
        return true;
    }
    bool rails_valides(){return !alerte && masque==7 && vigie.autorise(t);}
    bool lire(h172::Mesure& m){
        ++lectures;t+=200;
        if(retard)return false;
        // Temps modélisés à partir des franchissements H171 Nappe.
        auto tension=[&](unsigned j,T delai,int haut){
            if((masque&(1u<<j)) || (off[j] && t-off[j]<delai))return haut;
            if(int(j)==rebond && off[j] && t-off[j]>=delai+250)return 150;
            return 0;
        };
        Aval a{tension(0,2027,2800),tension(1,2127,2800),tension(2,695,1500)};
        m={1,t,t,a.arret(),5,true,false};return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur || o==Ordre::couper_av || o==Ordre::couper_io){
            const unsigned j=o==Ordre::couper_coeur?2:o==Ordre::couper_av?1:0;
            assert(j==2-arrets%3);++arrets;
            if(int(o)==erreur_ordre)return false;
            masque&=~(1u<<j);off[j]=t;
        }
        return int(o)!=erreur_ordre;
    }
    bool executer(Etape e,Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        const unsigned duree=e==Etape::repos_arm_bas?2000:e==Etape::coeur_stable_5ms?5000:
          e==Etape::attendre_pwdn_1ms_et_xclk_2ms?2000:e==Etape::verifier_arm_bas_32ms?32000:
          e==Etape::confirmer_gpio12_puis_38?33000:e==Etape::attendre_reset_haut_20ms?20000:100;
        for(unsigned i=0;i<duree;i+=100){
            t+=100;
            if(int(e)==erreur_etape && i==0){alerte=true;vigie.alerte();}
            if(!vigie.observer(echantillon(),t))return false;
        }
        return true;
    }
    Echantillon echantillon(){
        h165::Mesure adc{802,7,true,true};
        Aval a{masque&1?2788:0,masque&2?2784:0,masque&4?1481:0};
        return {1,t,3500,adc,adc,a.marche(),5,true};
    }
};
struct Liaison : Banc {
    h172::Adaptateur<Banc> mesures{*this,1};
    bool appliquer(Ordre o){
        if(o==Ordre::mesurer_coeur || o==Ordre::mesurer_av || o==Ordre::mesurer_io){
            bool ok=mesures.appliquer(o);
            return ok && int(o)!=erreur_ordre;
        }
        return Banc::appliquer(o);
    }
};
void cycle(int etape,int ordre,int rebond,bool retard){
    Liaison b;
    Dates seq;
    auto init=couper_video(b,true);
    assert(init.erreurs==panne_initiale && b.arrets==3 && !b.masque);
    for(int i=0;i<3;i++)assert(b.bouton(P::usb,1000)==Action::rien);
    assert(b.bouton(P::purge_libre,50000)==Action::rien);
    assert(b.bouton(P::pression,50000)==Action::rien);
    assert(b.bouton(P::maintien,2000000)==Action::rien);
    assert(b.bouton(P::liberation,50000)==Action::lancer);
    const T debut=b.t;
    for(unsigned i=0;i<220 && seq.etat()!=Etat::pret;i++){
        b.t=debut+i*100;
        auto v=b.echantillon();
        seq.observer(b,{v.date,v.sys_mv,v.io,v.av,v.aval_mv,5,true},i==0);
    }
    assert(seq.etat()==Etat::pret && b.nb==3 && b.masque==7);
    assert(b.ordre[1]-b.ordre[0]>=6000 && b.ordre[2]-b.ordre[1]>=6000);
    assert(b.vigie.observer(b.echantillon(),b.t));
    b.erreur_etape=etape;
    const bool marche=seq.armer(b,b.t);
    assert(marche==(etape<0));
    if(marche){
        assert(b.bouton(P::pression,100)==Action::rien);
        for(unsigned i=0;i<19999;++i){
            b.t+=100;assert(b.vigie.observer(b.echantillon(),b.t));
        }
        assert(b.bouton(P::maintien,100)==Action::couper);
        assert(b.vigie.observer(b.echantillon(),b.t));
        b.erreur_ordre=ordre;b.rebond=rebond;b.retard=retard;
        assert(seq.eteindre(b)==(ordre<0 && rebond<0 && !retard));
    }
    assert(b.arrets==6);
    bool ok=etape<0 && ordre<0 && rebond<0 && !retard;
    assert(seq.etat()==(ok?Etat::repos:Etat::defaut));
    if(ok)assert(!b.masque);
    for(int i=0;i<3;i++){
        assert(b.bouton(P::usb,1000)==Action::rien);
        auto v=b.echantillon();
        seq.observer(b,{v.date,v.sys_mv,v.io,v.av,v.aval_mv,5,true},false);
    }
    assert(b.nb==3);
    std::cout<<etape<<';'<<ordre<<';'<<rebond<<';'<<retard<<';'<<ok<<';'<<b.masque<<';'<<b.lectures<<';'<<b.nb<<';'<<b.arrets<<'\n';
}
int main(){
    std::cout<<"Etape;Ordre;Retour;Absence;Confirme;Masque_final;Lectures_arret;Activations;Coupures\n";
    cycle(-1,-1,-1,false);
    for(int i=0;i<int(Etape::nombre);++i)cycle(i,-1,-1,false);
    for(int i=0;i<int(Ordre::nombre);++i)cycle(-1,i,-1,false);
    for(int i=0;i<3;++i)cycle(-1,-1,i,false);
    cycle(-1,-1,-1,true);
}
