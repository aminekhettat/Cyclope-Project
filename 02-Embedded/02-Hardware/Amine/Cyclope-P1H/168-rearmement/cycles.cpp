#include "reprise.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h168;
using P=Preuve;
constexpr unsigned go=2300000;
struct Banc {
    unsigned commandes=0,masques=0,activations=0,erreurs=0;
    bool valide=true;
    std::uint64_t t=0;
    bool isoler(){return true;}
    bool activer(unsigned n){
        assert(masques==(1u<<n)-1);masques|=1u<<n;++activations;return true;
    }
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur)commandes|=4;
        if(o==Ordre::couper_av)commandes|=2;
        if(o==Ordre::couper_io)commandes|=1;
        if(erreurs&bit(o))return false;
        if(o==Ordre::couper_coeur)masques&=3;
        if(o==Ordre::couper_av){if(!erreurs)assert(!(masques&4));masques&=5;}
        if(o==Ordre::couper_io){if(!erreurs)assert(!(masques&6));masques&=6;}
        return true;
    }
    bool rails_valides(){return valide;}
    auto temps_us(){return t;}
    bool executer(Etape e,Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        if(e==Etape::verifier_arm_bas_32ms)t+=32000;
        if(e==Etape::confirmer_gpio12_puis_38)t+=33000;
        if(e==Etape::attendre_reset_haut_20ms)t+=20000;
        return true;
    }
};
Echantillon lire(unsigned age){
    h165::Mesure adc{802,7,true,true};
    return {1,go+age,3500,adc,adc,{age>=4500?2788:0,age>=10500?2784:0,
              age>=12900?1481:0},5,true};
}
void depart(Reprise& r,Banc& b){
    r.reset(b);
    r.evenement(b,{50000,1,1,P::purge_libre});
    r.evenement(b,{100000,1,2,P::pression});
    r.evenement(b,{2100000,1,3,P::maintien});
    assert(!b.activations);
    r.evenement(b,{go,1,4,P::liberation});
}
int main(){
    std::cout<<"Groupe;Essais;Refus;Videos\n";
    for(unsigned stop=0;stop<=17900;stop+=100){
        Reprise r{1};Banc b;depart(r,b);
        for(unsigned t=0;t<=stop;t+=100)r.lecture(b,lire(t),go+t);
        assert(r.etat()!=Etat::defaut);
        auto n=b.activations;
        Reprise reset{2};reset.reset(b);
        assert(!b.masques);
        reset.evenement(b,{1,2,1,P::usb});
        reset.evenement(b,{2,2,2,P::maintien});
        reset.evenement(b,{3,2,3,P::liberation});
        reset.lecture(b,lire(stop),go+stop);
        assert(!reset.armer(b,go+stop) && !b.masques && n==b.activations);
        reset.evenement(b,{go+stop+1,1,4,P::liberation});
        assert(reset.etat()==Etat::defaut);
    }
    std::cout<<"Reset;180;180;0\n";
    for(unsigned def=0;def<15;++def){
        Reprise r{1};Banc b;depart(r,b);
        for(unsigned t=0;t<=17900;t+=100){
            auto v=lire(t);
            switch(def){
                case 0:v.io.mv=786;break;
                case 1:v.av.mv=819;break;
                case 2:v.io.qualifiee=false;break;
                case 3:v.av.stabilisee=false;break;
                case 4:v.aval_qualifie=false;break;
                case 5:v.session=0;break;
                case 6:v.date-=251;break;
                case 7:v.date+=1;break;
                case 8:case 9:case 10:v.aval_mv[def-8]=0;break;
                case 11:v.sys_mv=3204;break;
                case 12:if(t==15000)v.aval_mv[0]=2703;break;
                case 13:v.aval_mv[1]=2800;break;
                case 14:if(t==12000)r.verifier(b,go+t+151);break;
            }
            r.lecture(b,v,go+t);
        }
        assert(r.etat()==Etat::defaut && !b.masques && !r.armer(b,go+17900));
        if(def<8 || def==11 || def==13)assert(!b.activations);
        if(def>=8 && def<=10)assert(b.activations==def-7);
    }
    std::cout<<"Acquisition;15;15;0\n";
    for(unsigned i=0;i<14;++i){
        auto o=static_cast<Ordre>(i);
        if(o==Ordre::finir_trame || o==Ordre::repos_sccb)continue;
        Reprise r{1};Banc b;b.erreurs=bit(o);depart(r,b);
        assert((r.erreurs_coupure()&bit(o))!=0);
        assert(r.etat()==Etat::defaut && !b.activations);
    }
    std::cout<<"Coupure;12;12;0\n";
    for(bool valide:{false,true}){
        Reprise r{1};Banc b;depart(r,b);
        for(unsigned t=0;t<=17900;t+=100)r.lecture(b,lire(t),go+t);
        assert(r.etat()==Etat::pret && b.masques==7);
        b.t=go+17900;b.valide=valide;
        assert(r.armer(b,b.t)==valide);
        if(valide){
            assert(r.etat()==Etat::video);
            r.evenement(b,{b.t+10,1,5,P::pression});
            for(unsigned t=100;t<=2000000;t+=100){
                auto v=lire(17900);v.date=b.t+t;
                r.lecture(b,v,v.date);
            }
            assert(r.etat()==Etat::video);
            r.evenement(b,{b.t+2000010,1,6,P::maintien});
            assert(r.etat()==Etat::repos);
        } else assert(r.etat()==Etat::defaut);
        assert(!b.masques);
    }
    std::cout<<"Armement;2;1;1\n";
    for(unsigned i=0;i<5;++i){
        Banc b;Reprise r{1};r.reset(b);
        r.evenement(b,{50000,1,1,P::purge_libre});
        r.evenement(b,{100000,1,2,P::pression});
        if(i)r.evenement(b,{2100000,1,3,P::maintien});
        if(i<2){
            r.verifier(b,8099999);assert(r.etat()==Etat::repos);
            r.verifier(b,8100000);
        }else{
            r.evenement(b,{go,1,4,P::liberation});
            if(i==2){r.verifier(b,go+250);assert(r.etat()==Etat::repos);r.verifier(b,go+251);}
            if(i==3){auto v=lire(0);--v.date;r.lecture(b,v,go);}
            if(i==4){r.lecture(b,lire(0),go);r.verifier(b,go+251);}
        }
        assert(r.etat()==Etat::defaut && !b.activations);
    }
    std::cout<<"Silence;5;5;0\n";
    for(unsigned j=0;j<14;++j){
        if(j==1 || j==2)continue;
        Banc b;Reprise r{1};depart(r,b);
        for(unsigned t=0;t<=17900;t+=100)r.lecture(b,lire(t),go+t);
        assert(b.masques==7);b.commandes=0;b.erreurs=1u<<j;
        r.evenement(b,{go+18000,1,5,P::defaut});
        assert(r.etat()==Etat::defaut && (b.commandes&7)==7);
        assert(r.erreurs_coupure()&(1u<<j));
        r.evenement(b,{go+19000,1,6,P::purge_libre});
        assert(r.etat()==Etat::defaut && b.activations==3);
    }
    std::cout<<"Defaut_actif;12;12;0\n";
    for(unsigned i=0;i<4;++i){
        Banc b;Reprise avant{1};depart(avant,b);
        for(unsigned t=0;t<=17900;t+=100)avant.lecture(b,lire(t),go+t);
        assert(b.masques==7);b.t=go+17900;assert(avant.armer(b,b.t));
        Reprise apres{2};apres.reset(b);assert(!b.masques);
        apres.evenement(b,{10,2,1,P::usb});
        apres.evenement(b,{50010,2,2,P::purge_libre});
        apres.evenement(b,{100000,2,3,P::pression});
        apres.evenement(b,{2100000,2,4,P::maintien});
        apres.evenement(b,{go,2,5,P::liberation});
        for(unsigned t=0;t<=17900;t+=100){
            auto v=lire(t);v.session=2;
            if(i<3 && !t)v.aval_mv[i]=96;
            apres.lecture(b,v,go+t);
        }
        b.t=go+17900;
        assert(apres.armer(b,b.t)==(i==3));
        if(i<3)assert(apres.etat()==Etat::defaut && !b.masques && b.activations==3);
    }
    std::cout<<"Reprise;4;3;1\n";
}
