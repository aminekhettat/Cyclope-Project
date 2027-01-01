#include "session.hpp"
#include <cassert>
#include <iostream>
using namespace cyclope::h213;
struct Memoire {
    Mot mot=repos;
    unsigned masque=15;
    bool lisible=true,acquit=true;
    bool enregistrer(Mot m){
        for(unsigned j=0;j<4;j++)if(masque&(1u<<j))mot[j]=m[j];
        return acquit && masque==15;
    }
    EtatLu lire()const{return {lisible,mot};}
};
bool geste(Session& s,Memoire& m,unsigned id,unsigned cas,bool alim=true){
    unsigned n=0;
    auto action=[&](Preuve p,unsigned t){return s.traiter({t,id,++n,p},alim,m);};
    if(cas==1)return action(Preuve::usb,1);
    assert(!action(Preuve::purge_libre,50000));
    assert(!action(Preuve::pression,100000));
    if(cas==2)return action(Preuve::liberation,200000);
    assert(!action(Preuve::maintien,2100000));
    if(cas==3)return action(Preuve::maintien,8200000);
    if(cas==4)assert(!action(Preuve::usb,2150000));
    return action(Preuve::liberation,2200000);
}
void reset(const char* type,unsigned mask,Mot mot,bool propre){
    unsigned departs=0,parasites=0;
    for(unsigned i=0;i<9;i++){
        Memoire m{mot};m.lisible=i!=6;
        Session s(2,m.lire(),i!=7);
        bool go=geste(s,m,i==5?1:2,i,i!=8);
        assert(go==(i==0 && propre));
        departs+=go;parasites+=go && i!=0;
        if(go)assert(m.mot==ouvert);
    }
    std::cout<<type<<';'<<mask<<';'<<propre<<';'<<departs<<';'<<parasites<<'\n';
}
int main(){
    std::cout<<"Evenement;Injection;Repos_valide;Departs;Parasites\n";
    for(unsigned mask=0;mask<16;mask++){
        Memoire m;m.masque=mask;Session a(1,m.lire(),true);
        bool go=geste(a,m,1,0);assert(go==(mask==15));
        reset("ouverture",mask,m.mot,mask==0);
        // Témoin qui n'enregistre qu'après l'apparition de la faute.
        Memoire ancien;ancien.masque=mask;ancien.enregistrer(faute);
        reset("temoin_tardif",mask,ancien.mot,mask==0);
        for(unsigned cas=0;cas<3;cas++){
            Memoire n;Session b(1,n.lire(),true);
            assert(geste(b,n,1,0));n.masque=mask;
            bool fin=b.fermer(cas!=0,cas!=1,n);
            assert(fin==(mask==15 && cas==2));
            reset(cas==0?"defaut":cas==1?"repos_absent":"normal",mask,n.mot,fin);
        }
    }
    for(Mot w:{ouvert,faute,repos})for(unsigned j=0;j<32;j++){
        Mot x=w;x[j/8]^=1u<<(j%8);
        reset(w==ouvert?"bit_ouvert":w==faute?"bit_defaut":"bit_repos",j,x,false);
    }
    reset("vierge",0,Mot{255,255,255,255},false);
    for(unsigned i=0;i<2;i++){
        Memoire m;Session s(1,m.lire(),true);
        m.lisible=i==0;m.acquit=i==1;
        assert(!geste(s,m,1,0));
        reset("non_confirme",i,m.mot,false);
    }
}
