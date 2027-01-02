#include "../172-repos/repos.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope::h172;
// Dernière valeur trop haute à k-1. Retard établi avant k-1.
void verifier(Temps k,Temps periode,Temps retard,Temps attente) {
    Confirmation test(1,0,2);
    Issue etat=Issue::attente;
    Temps fin=0;
    auto lire=[&](Temps t){
        assert(etat==Issue::attente);
        fin=t+(t==1?0:(t==101?retard/2:retard));
        Mesure m{1,t,fin,{0,0,t>=k?95:96},5,true,false};
        etat=test.observer(m);
    };
    lire(1);lire(101);lire(201);
    const Temps n=(k-202+99)/100;
    for(Temps j=1;j<n;++j)lire(201+(k-202)*j/n);
    lire(k-1);
    const auto premier=k-1+periode;
    lire(premier);
    for(Temps d=periode;d<499;d+=periode)lire(premier+d);
    lire(premier+499);
    lire(premier+499+periode);
    assert(fin==attente);
    assert(etat==(fin>4000?Issue::delai:Issue::confirme));
    std::cout<<k<<';'<<periode<<';'<<retard<<';'<<fin<<';'<<(fin>4000?"delai":"confirme")<<'\n';
}
int main(){
    std::cout<<"Seuil_us;Pas_us;Retard_us;Fin_us;Decision\n";
    for(Temps d:{0,1}){
        verifier(2752+d,250,250,4000+d);
        verifier(3252+d,100,50,4000+d);
    }
}
