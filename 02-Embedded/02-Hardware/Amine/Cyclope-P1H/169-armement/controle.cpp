#include "vigie.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h169;
using T=std::uint64_t;
h168::Echantillon bon(T t){
    h165::Mesure adc{802,7,true,true};
    return {1,t,3500,adc,adc,{2788,2784,1481},5,true};
}
struct Banc {
    enum class Mode { bornes, releves, alerte };
    T t=0,debut,fin,prochain;
    unsigned pas,rail,coupes=0;
    Mode mode;
    Vigie vigie;
    Banc(T a,T b,unsigned p,unsigned phase,unsigned voie,Mode m):
      debut(a),fin(b),prochain(phase?phase:p),pas(p),rail(voie),mode(m),vigie(1,p){
        assert(vigie.observer(bon(0),0));
    }
    bool bas(T maintenant){return maintenant>=debut && maintenant<fin;}
    bool rails_valides(){
        return mode==Mode::bornes?!bas(t):vigie.autorise(t);
    }
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur)coupes|=4;
        if(o==Ordre::couper_av)coupes|=2;
        if(o==Ordre::couper_io)coupes|=1;
        return true;
    }
    bool executer(Etape e,Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        T duree=0;
        switch(e){
        case Etape::repos_arm_bas:duree=2000;break;
        case Etape::coeur_stable_5ms:duree=5000;break;
        case Etape::impulsion_1us:duree=1;break;
        case Etape::attendre_pwdn_1ms_et_xclk_2ms:duree=2000;break;
        case Etape::verifier_arm_bas_32ms:duree=32000;break;
        case Etape::confirmer_gpio12_puis_38:duree=33000;break;
        case Etape::attendre_reset_haut_20ms:duree=20000;break;
        default:break;
        }
        const T fin_etape=t+duree;
        while(mode!=Mode::bornes && prochain<=fin_etape){
            if(mode==Mode::alerte && debut>t && debut<=prochain){
                t=debut;return vigie.alerte();
            }
            t=prochain;prochain+=pas;
            auto v=bon(t);
            if(bas(t))v.aval_mv[rail]=h168::Rails::minima[rail]+4;
            if(!vigie.observer(v,t))return false;
        }
        if(mode==Mode::alerte && debut>t && debut<=fin_etape){
            t=debut;return vigie.alerte();
        }
        t=fin_etape;
        return true;
    }
};
int main(){
    for(unsigned i=0;i<12;i++){
        Vigie m(1,100);
        assert(!m.autorise(0) && m.observer(bon(0),0));
        auto v=bon(100);
        switch(i){
        case 0:v.session=2;break;
        case 1:v.date=0;break;
        case 2:v.date=101;break;
        case 3:v.io.mv=786;break;
        case 4:v.av.qualifiee=false;break;
        case 5:v.sys_mv=3204;break;
        case 6:v.aval_qualifie=false;break;
        case 7:v.aval_mv[0]=2704;break;
        case 8:v.aval_mv[1]=2996;break;
        case 9:v.aval_mv[2]=1571;break;
        case 10:assert(!m.autorise(101));break;
        case 11:m.alerte();break;
        }
        assert(!m.observer(v,100));
        assert(!m.observer(bon(200),200) && !m.autorise(200));
    }
    std::cout<<"Rail;Debut_us;Fin_us;Pas_us;Phases;Ignores_bornes;Ignores_releves;Ignores_alerte_ideale;Latence_max_detectee_us\n";
    unsigned rail,a,b,cas=0;
    while(std::cin>>rail>>a>>b){
        assert(rail<3 && a>9001 && b<41001 && a<b);
        ++cas;
        for(unsigned pas:{10,25,50,100,250}){
            unsigned echecs[3]={};T delai=0;
            for(unsigned phase=0;phase<pas;++phase){
                for(unsigned j=0;j<3;j++){
                    Banc carte(a,b,pas,phase,rail,static_cast<Banc::Mode>(j));
                    bool jeton=true;
                    auto r=demarrer(carte,jeton);
                    assert(!jeton);
                    if(r.pret){
                        assert(!carte.coupes && carte.t==94001);
                        ++echecs[j];
                    }else{
                        assert(carte.coupes==7 && carte.t>=a && carte.t<b);
                        if(j==1 && carte.t-a>delai)delai=carte.t-a;
                    }
                }
            }
            assert(echecs[0]==pas && echecs[1]==(pas>b-a?pas-(b-a):0) && !echecs[2]);
            std::cout<<rail<<';'<<a<<';'<<b<<';'<<pas<<';'<<pas<<';'<<echecs[0]<<';'<<echecs[1]<<';'<<echecs[2]<<';'<<delai<<'\n';
        }
    }
    assert(cas==3);
}
