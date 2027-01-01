#include "repli.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope;
using namespace cyclope::h172;
using T=std::uint64_t;
struct Banc {
    unsigned panne,mode,actif=7,compte[3]{},etape=0,lectures=0;
    T t=0,fin[3]{};
    bool rails_valides(){return true;}
    T temps(){return t;}
    bool appliquer(Ordre o){
        if(o!=Ordre::couper_coeur && o!=Ordre::couper_av && o!=Ordre::couper_io)return true;
        unsigned i=o==Ordre::couper_coeur?0:o==Ordre::couper_av?1:2;
        assert(i>=etape && i<=etape+1);
        etape=i;
        bool premier=!compte[i]++;
        t+=10;
        bool pb=bool(panne&(1u<<i));
        if(pb && (premier || mode==2 || mode==3)){
            if(mode<=3)return mode%2==1;
        }
        if(actif&(1u<<i)){
            actif&=~(1u<<i);
            fin[i]=t;
        }
        return !(pb && premier && mode==4);
    }
    bool lire(Mesure& m){
        ++lectures;t+=200;
        if(mode==5 && (panne&(1u<<etape)))return false;
        m={1,t,t,{},5,true,false};
        const T delai[3]={695,2127,2027};
        for(unsigned j=0;j<3;j++)
            m.mv[j]=((actif&(1u<<j)) || t-fin[j]<delai[j])?(j?2800:1500):0;
        return true;
    }
};
struct Sonde {
    int faute,voie;
    T t=0;
    T temps(){return t;}
    bool lire(Mesure& m){
        t+=200;
        m={1,t,t,{0,0,t<1000?2800:0},5,true,false};
        if(t==1200){
            switch(faute){
                case 0:m.mv[voie]=96;break;
                case 1:m.mv[voie]=-6;break;
                case 2:m.session=2;break;
                case 3:m.alerte=true;break;
                case 4:m.qualifiee=false;break;
                case 5:m.erreur_mv=6;break;
                case 6:m.acquisition-=200;break;
                case 7:m.reception+=1;break;
                case 8:m.mv[voie]=95;break;
            }
        }
        return true;
    }
};
int main(){
    for(int f=0;f<=8;++f)for(int voie=0;voie<3;++voie){
        Sonde b{f,voie};
        Adaptateur<Sonde> a{b,1};
        h192::Repli<decltype(a)> r{a};
        assert(!r.repos_apres_defaut() && b.t==0);
        r.tentatives=1;
        assert(r.repos_apres_defaut()==(f==8));
    }
    std::cout<<"Mode;Pannes;Actif_sans;Actif_avec;Erreurs;Nouvelles_ecritures;Non_confirmees;Temps_sans_us;Temps_avec_us;Lectures;Repos_apres_defaut;Temps_total_us\n";
    for(unsigned mode=0;mode<6;++mode)for(unsigned panne=0;panne<8;++panne){
        Banc a{panne,mode},b{panne,mode};
        Adaptateur<Banc> avant{a,1},apres{b,1};
        h192::Repli<decltype(apres)> essai{apres};
        auto x=couper_video(avant,false),y=couper_video(essai,false);
        assert(x.fin_confirmee==!panne && y.fin_confirmee==!panne);
        assert(a.actif==(mode<=3?panne:0));
        assert(b.actif==(mode==2 || mode==3?panne:0));
        unsigned retry=0,echec=0;
        for(unsigned i=0;i<3;i++){
            assert(a.compte[i]==1 && b.compte[i]>=1 && b.compte[i]<=2);
            if(b.compte[i]==2)++retry;
            if(essai.non_confirme&bit(Ordre(unsigned(Ordre::couper_coeur)+i*2)))++echec;
            if(panne&(1u<<i)){
                auto o=Ordre(unsigned(Ordre::couper_coeur)+i*2+(mode==1 || mode==3 || mode==5));
                assert(y.erreurs&bit(o));
            }
        }
        assert(retry<=3 && b.t<=12660);
        const auto temps=b.t;
        const bool bas=essai.repos_apres_defaut();
        if(bas!=bool(panne && !b.actif && !(mode==5 && (panne&4))))std::cerr<<mode<<" "<<panne<<" "<<bas<<"\n";
        assert(bas==bool(panne && !b.actif && !(mode==5 && (panne&4))));
        assert(b.t-temps<=4000 && y.fin_confirmee==!panne);
        std::cout<<mode<<';'<<panne<<';'<<a.actif<<';'<<b.actif<<';'<<y.erreurs<<';'<<retry<<';'<<echec<<';'<<a.t<<';'<<temps<<';'<<b.lectures<<';'<<bas<<';'<<b.t<<'\n';
    }
}
