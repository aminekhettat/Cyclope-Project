#include "continuite.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h212;
struct Banc {
    T t=0,dernier=0,perte=0,retour=0;
    unsigned phase=0,largeur=1000,mode=0,etape=0,ordre=0;
    T temps_us()const{return t;}
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur){assert(ordre==0);++ordre;}
        if(o==Ordre::couper_av){assert(ordre==1);++ordre;}
        if(o==Ordre::couper_io){assert(ordre==2);++ordre;}
        return true;
    }
    bool rails_valides(){auto m=mesure();return m.conforme && t-m.date<=250;}
    Mesure mesure(){
        bool incident=t>=perte && t<retour;
        if(!incident || mode!=1)dernier=t;
        return {dernier,!(incident && mode==2)};
    }
    template<class F> bool pendant(Etape e,Mesures& m,F f){
        m={2000,1000,100000,33000,32000,22000};
        T duree=h210::minimum(e);
        if(e==Etape::repos_arm_bas)duree=2000;
        if(e==Etape::verifier_arm_bas_32ms)duree=32000;
        if(e==Etape::confirmer_gpio12_puis_38)duree=33000;
        if(e==Etape::impulsion_1us)duree=1;
        if(unsigned(e)==etape && mode){
            perte=t+500+phase;retour=perte+largeur;
        }
        const T fin=t+duree;
        while(t<fin){
            t+=fin-t<100?fin-t:100;
            if(!f())return false;
        }
        return true;
    }
    bool executer(Etape e,Mesures& m){return pendant(e,m,[](){return true;});}
};
template<class B> bool test(B& b,Etape e,unsigned mode){
    b.etape=unsigned(e);b.mode=mode;
    bool jeton=true;
    auto r=demarrer(b,jeton);
    assert(!jeton);
    if(!r.pret)assert(r.cause==e && b.ordre==3);
    return r.pret;
}
int main(){
    std::cout<<"Etape;Mode;Phase_us;Largeur_us;H210;H212;Latence_us;Coupures\n";
    for(auto e:{Etape::repos_arm_bas,Etape::coeur_stable_5ms,Etape::attendre_pwdn_1ms_et_xclk_2ms,
                Etape::verifier_arm_bas_32ms,Etape::confirmer_gpio12_puis_38,Etape::attendre_reset_haut_20ms}){
        for(unsigned mode:{0,1,2})for(unsigned phase=0;phase<100;++phase)for(unsigned largeur:{20,60,120,1000}){
            if(!mode && (phase || largeur!=20))continue;
            h210::Attente<Banc> a;
            h210::Attente<Suivi<Banc>> b;
            a.phase=b.phase=phase;a.largeur=b.largeur=largeur;
            bool old=test(a,e,mode),ok=test(b,e,mode);
            unsigned delai=(100-phase)%100;
            bool attendu=!mode || largeur<=delai+(mode==1?100:0);
            assert(old && ok==attendu);
            assert(ok || b.t-b.perte==delai+(mode==1?200:0));
            std::cout<<unsigned(e)<<';'<<mode<<';'<<phase<<';'<<(mode?largeur:0)<<';'<<old<<';'<<ok<<';'<<(ok?0:b.t-b.perte)<<';'<<b.ordre<<'\n';
        }
    }
    for(T dt:{249,250,251,500}){
        Continuite c(1000);
        assert(c.verifier(1000+dt,{1000+dt,true})==(dt<=250));
        if(dt>250)assert(!c.verifier(1001+dt,{1001+dt,true}));
    }
    for(Mesure m: {Mesure{999,true},Mesure{1101,true},Mesure{1100,false}}){
        Continuite c(1000);assert(!c.verifier(1100,m));assert(!c.verifier(1101,{1101,true}));
    }
}
