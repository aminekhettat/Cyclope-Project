#include "coupure.hpp"
#include <cassert>
#include <cstdio>
using namespace cyclope;
struct Carte {
    unsigned echecs,perte,lectures=0,tentes=0;
    int precedent=-1;
    bool rails_valides() { return ++lectures!=perte; }
    bool appliquer(Ordre o) {
        assert(static_cast<int>(o)>precedent);
        precedent=static_cast<int>(o);
        tentes|=bit(o);
        return (echecs&bit(o))==0;
    }
};
int main(){
    const unsigned tous=bit(Ordre::nombre)-1;
    const unsigned optionnels=bit(Ordre::finir_trame)|bit(Ordre::repos_sccb);
    unsigned n=0,succes=0;
    for(unsigned e=0;e<=tous;e++)
    for(unsigned p=0;p<3;p++)
    for(unsigned defaut=0;defaut<2;defaut++){
        Carte c{e,p};
        auto b=couper_video(c,defaut);
        assert((c.tentes|optionnels)==tous);
        assert((b.erreurs&tous)==(e&c.tentes));
        bool trame=!defaut && !(e&1) && p!=1;
        assert(bool(c.tentes&bit(Ordre::finir_trame))==trame);
        bool bus=trame && !(e&bit(Ordre::finir_trame)) && p!=2;
        assert(bool(c.tentes&bit(Ordre::repos_sccb))==bus);
        assert(b.fin_confirmee==(!defaut && !e && !p));
        succes+=b.fin_confirmee;
        ++n;
    }
    std::printf("%u scénarios, %u arrêt nominal, ordre de repli vérifié\n",n,succes);
}
