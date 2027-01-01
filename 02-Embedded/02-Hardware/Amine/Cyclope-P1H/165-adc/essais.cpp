#include "intervalle.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope::h165;
int main() {
    std::cout << "Erreur_mV;Premier_mV;Dernier_mV;Admis;Verifies\n";
    for (int e : {0, 6, 7, 10, 15, 20, 25, 50}) {
        int n=0, premier=-1, dernier=-1;
        for (int x=0; x<=1100; ++x) {
            assert(amont({x,e,false,true})==Verdict::inconnu);
            assert(amont({x,e,true,false})==Verdict::inconnu);
            bool ok=true;
            for (double a : {24875.1,24924.9})
                for (double b : {9990.,10010.})
                    for (int ecart : {-e,e}) {
                        const double rail=(x+ecart)*(1+a/b);
                        ok=ok && rail>=2716 && rail<=2884;
                    }
            assert((amont({x,e,true,true})==Verdict::compatible)==ok);
            if (ok) { if (!n) premier=x; ++n; dernier=x; }
        }
        assert(!n || n==dernier-premier+1);
        std::cout << e << ';' << premier << ';' << dernier << ';' << n << ";1101\n";
    }
    for (Mesure m : {Mesure{-1,6,true,true},{1101,6,true,true},{802,-1,true,true},{802,1101,true,true}})
        assert(amont(m)==Verdict::inconnu);
}
