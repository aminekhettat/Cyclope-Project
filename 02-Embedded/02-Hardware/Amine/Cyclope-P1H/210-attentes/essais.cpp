#include "attente.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h168;
using namespace cyclope::h210;
struct Banc {
    unsigned duree[3]={5000,2000,20000};
    unsigned masque=0,ordre=0,n=0;
    std::uint64_t t=0;
    bool isoler(){return true;}
    bool activer(unsigned i){assert(i==n++);masque|=1u<<i;return true;}
    auto temps_us() const{return t;}
    bool rails_valides(){return true;}
    bool appliquer(Ordre o){
        if(o==Ordre::couper_coeur){assert(ordre++==0);masque&=3;}
        if(o==Ordre::couper_av){assert(ordre++==1);masque&=5;}
        if(o==Ordre::couper_io){assert(ordre++==2);masque&=6;}
        return true;
    }
    bool executer(Etape e,Mesures& m){
        m={2000,1000,100000,33000,32000,22000};
        switch(e){
        case Etape::repos_arm_bas:t+=2000;break;
        case Etape::coeur_stable_5ms:t+=duree[0];break;
        case Etape::impulsion_1us:t++;break;
        case Etape::attendre_pwdn_1ms_et_xclk_2ms:t+=duree[1];break;
        case Etape::verifier_arm_bas_32ms:t+=32000;break;
        case Etape::confirmer_gpio12_puis_38:t+=33000;break;
        case Etape::attendre_reset_haut_20ms:t+=duree[2];break;
        default:break;
        }
        return true;
    }
};
template<class B> bool essai(unsigned x,unsigned y,unsigned z){
    B b;b.duree[0]=x;b.duree[1]=y;b.duree[2]=z;
    h209::Dates d;
    h165::Mesure a{802,7,true,true};
    for(b.t=0;b.t<=21000;b.t+=250){
        unsigned m=b.masque;
        d.observer(b,{b.t,3500,a,a,{m&1?2788:0,m&2?2784:0,m&4?1481:0},5,true},b.t==0);
    }
    assert(d.etat()==Etat::pret);
    bool ok=d.armer(b,b.t);
    if(ok)assert(d.etat()==Etat::video && b.masque==7 && !b.ordre);
    else assert(d.etat()==Etat::defaut && b.ordre==3 && !b.masque && !d.armer(b,b.t));
    return ok;
}
int main(){
    std::cout<<"Coeur_us;XCLK_us;Reset_us;Avant;Avec;Attendu\n";
    unsigned total=0,avant=0,apres=0;
    for(unsigned x:{0,4999,5000,5001})
    for(unsigned y:{0,1999,2000,2001})
    for(unsigned z:{0,19999,20000,20001}){
        bool old=essai<Banc>(x,y,z),guard=essai<Attente<Banc>>(x,y,z);
        bool attendu=x>=5000 && y>=2000 && z>=20000;
        assert(guard==attendu);
        ++total;avant+=old;apres+=guard;
        std::cout<<x<<';'<<y<<';'<<z<<';'<<old<<';'<<guard<<';'<<attendu<<'\n';
    }
    assert(total==64 && avant==64 && apres==8);
}
