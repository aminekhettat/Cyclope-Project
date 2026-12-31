#include "cadence.hpp"
#include <initializer_list>
#include <cassert>
#include <cstdio>
template<unsigned Ips> void essai() {
    using C = cyclope::Cadence<Ips>;
    C c;
    const int64_t T = 1000000 / Ips, t = INT64_C(5000000000);
    assert(c.verifier(t,false).etat==C::INTERDIT);
    assert(c.verifier(t,true).etat==C::CAPTURER);
    assert(c.verifier(t,true).attente_us==T);
    assert(c.verifier(t+23000,true).attente_us==T-23000);
    assert(c.verifier(t+T-1,true).attente_us==1);
    assert(c.verifier(t+T,true).etat==C::CAPTURER);
    assert(c.verifier(t+T-1,true).etat==C::HORLOGE_INVALIDE);
    assert(c.verifier(t+8*T+1,true).etat==C::CAPTURER);
    assert(c.verifier(t+8*T+2,true).attente_us==T-1);
    assert(c.verifier(t+8*T+3,false).etat==C::INTERDIT);
    assert(c.verifier(t+8*T+4,true).etat==C::CAPTURER);
    assert(c.verifier(INT64_MAX,true).etat==C::HORLOGE_INVALIDE);
    assert(c.verifier(-1,true).etat==C::HORLOGE_INVALIDE);
    for (int64_t charge : {23000LL,60000LL,160000LL,248000LL}) {
        C test;
        int64_t now=0, captures=0, fin=7200000000LL;
        while (now<fin) {
            auto result=test.verifier(now,true);
            if(result.etat==C::ATTENDRE) {
                assert(result.attente_us>0);
                now+=result.attente_us;
            } else {
                assert(result.etat==C::CAPTURER);
                ++captures;
                now+=charge;
            }
        }
        const int64_t step = charge>T ? charge:T;
        assert(captures==(fin+step-1)/step);
        std::printf("%u;%lld;%.4f;%.4f;%lld\n",Ips,(long long)charge,
                 1e6/(200000+charge),1e6/step,(long long)captures);
    }
}
int main() {
    std::puts("ips;occupation_us;ancien_ips;propose_ips;departs_2h");
    essai<5>();essai<10>();
}
