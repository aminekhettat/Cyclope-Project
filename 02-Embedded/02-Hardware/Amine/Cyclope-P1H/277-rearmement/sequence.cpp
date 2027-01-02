#include "../172-repos/repos.hpp"
#include <cassert>
#include <cmath>
#include <iostream>
using namespace cyclope::h172;
int main(){
    std::cout<<"Carte;Retour_uA;Voie;Cas;Confirmes;Delais;Retours;FinMax_us\n";
    for(bool ajout:{false,true})for(int i:{0,100})for(unsigned j=0;j<3;++j){
        int succes=0,delais=0,retours=0;
        Temps maxi=0;
        const double r=j?300:240, tau=r+ r*((j==2?1.6:1.1)+(ajout?.9:0));
        const double f=r*i/1000.;
        for(Temps p=167;p<=175;++p)for(Temps phase=1;phase<=p;++phase)for(int mode=0;mode<4;++mode){
            Confirmation c(1,0,j);
            Issue out=Issue::attente;
            for(Temps t=phase;out==Issue::attente;t+=p){
                const auto v=f+((j?2884:1575)-f)*std::exp(-double(t)/tau);
                const bool haut=mode==0 || (mode>=2 && (t/p+mode)%2==0);
                int mv=haut?int(std::floor(v+5)):int(std::ceil(v-5));
                assert(std::abs(mv-v)<=5);
                Mesure m{1,t,t+50,{0,0,0},5,true,false};
                m.mv[j]=mv;
                out=c.observer(m);
                if(out==Issue::confirme && m.reception>maxi)maxi=m.reception;
                assert(t<4300);
            }
            if(out==Issue::confirme)++succes;
            else if(out==Issue::delai)++delais;
            else {assert(out==Issue::retour);++retours;}
        }
        const int n=succes+delais+retours;
        assert(n==6156);
        if(!ajout)assert(succes==n);
        std::cout<<(ajout?"V2":"H227/V1")<<';'<<i<<';'<<j<<';'<<n<<';'<<succes<<';'<<delais<<';'<<retours<<';'<<maxi<<'\n';
    }
}
