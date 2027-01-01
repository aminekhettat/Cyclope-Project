#include "rails.hpp"
#include <cassert>
#include <iostream>
#include <vector>
using namespace cyclope;
using namespace cyclope::h157;
struct Banc {
    std::vector<Ordre> actions;
    unsigned sorties=0;
    int bloquer=-1;
    std::uint64_t horloge=0;
    bool isoler(){return true;}
    bool activer(unsigned n){assert(n==sorties);++sorties;return true;}
    bool appliquer(Ordre o){actions.push_back(o);return !(bloquer==-2 && o==Ordre::mesurer_coeur);}
    bool rails_valides(){return true;}
    std::uint64_t temps_us(){return horloge;}
    bool executer(Etape e, Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        if(e==Etape::verifier_arm_bas_32ms)horloge+=32000;
        if(e==Etape::confirmer_gpio12_puis_38)horloge+=33000;
        if(e==Etape::attendre_reset_haut_20ms)horloge+=20000;
        return int(e)!=bloquer;
    }
};
void essai(int cause,int blocage=-1){
    Rails r;Banc b;b.bloquer=blocage;
    for(unsigned t=0;t<=21000 && r.etat!=Etat::pret && r.etat!=Etat::defaut;t+=100){
        Lecture l{t,3600,2800,2800,{0,0,0},5,true};
        if(t>=4500)l.aval[0]=2788;
        if(t>=10500)l.aval[1]=2784;
        if(t>=12900)l.aval[2]=1481;
        if(cause==13 && t==7000){r.surveiller(b,t+151);break;}
        if(cause==16 && t<5500)l.aval[0]=0;
        if(cause==1)l.aval[0]=0;
        if(cause==2)l.aval[1]=0;
        if(cause==3)l.aval[2]=0;
        if(cause==4 && t==7000)l.aval[0]=2695;
        if(cause==5 && t==15000)l.sys=2988;
        if(cause==6)l.valide=false;
        if(cause==7 && t==1000)l.t_us=900;
        if(cause==8 && t==1000)l.t_us=1200;
        if(cause==9)l.aval[2]=1500;
        if(cause==10 && t==16000)l.aval[2]=1571;
        if(cause==11 && t==5000)l.aval[0]=2703;
        r.observer(b,l,t==0);
    }
    if(r.etat==Etat::pret){
        assert(r.dernier==17900);
        b.horloge=r.dernier;
        bool ok=r.armer(b,r.dernier+(cause==12?251:0));
        if(cause==14 || cause==15){
            assert(ok);
            if(cause==15)b.bloquer=-2;
            assert(r.eteindre(b)==(cause==14));
            assert(r.etat==(cause==14?Etat::repos:Etat::defaut));
            assert(b.actions.size()==14 && b.actions.back()==Ordre::mesurer_io);
            assert(b.actions[8]==Ordre::couper_coeur && b.actions[10]==Ordre::couper_av && b.actions[12]==Ordre::couper_io);
            r.observer(b,{200000,3600,2800,2800,{0,0,0},5,true});
            assert(r.etat==(cause==14?Etat::repos:Etat::defaut));
            std::cout<<cause<<';'<<blocage<<';'<<b.sorties<<';'<<int(r.erreur)<<'\n';
            return;
        }
        if(cause==0 && blocage<0){
            assert(ok && r.etat==Etat::video && !r.armer(b,b.horloge));
            r.observer(b,{b.horloge+100,3600,2800,2800,{2788,2784,1410},5,true});
        } else assert(!ok);
    }
    assert(r.etat==Etat::defaut);
    if(cause==16)assert(b.sorties==1 && r.erreur==Erreur::delai);
    if(cause>=1 && cause<=3) assert(b.sorties==unsigned(cause));
    if(cause==6 || cause==9) assert(!b.sorties);
    assert(b.actions.size()==12 && b.actions.front()==Ordre::interdire_capture);
    assert(b.actions[6]==Ordre::couper_coeur && b.actions[8]==Ordre::couper_av && b.actions[10]==Ordre::couper_io);
    r.observer(b,{200000,3600,2800,2800,{0,0,0},5,true},true);
    assert(r.etat==Etat::defaut && b.actions.size()==12);
    std::cout<<cause<<';'<<blocage<<';'<<b.sorties<<';'<<int(r.erreur)<<'\n';
}
int main(){
    std::cout<<"Cas;Etape_H113_invalide;Rails_commandes;Defaut_final\n";
    for(int c=0;c<=16;c++)essai(c);
    for(int i=0;i<int(Etape::nombre);i++)essai(0,i);
}
