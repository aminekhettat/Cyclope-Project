#include "batterie.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    Lecture base = {.bq_valide=true,.pack_confirme=true,.jauge_valide=true,
        .conversion_neuve=true,.reg16=0xa1,.reg1d=0x40,.reg1e=12,.reg26=0x40,
        .courant={0x90,1},.tension={0xb9,0x00},.soc={0x37,0x80}};
    Lecture l = base;
    Message m = decoder(l);
    assert(m.etat==PHASE_CC && m.courant_disponible && m.milliamperes==400);
    assert(m.jauge_disponible && m.millivolts==3700 && m.centiemes==5550);
    l.reg1e=4;
    assert(decoder(l).etat==SOURCE_SANS_CHARGE && !decoder(l).courant_disponible);
    l.reg1e=0;
    l.courant[0]=0x70;l.courant[1]=0xfe;
    assert(decoder(l).milliamperes==-400 && decoder(l).etat==BATTERIE);
    for (unsigned v=0;v<65536;v++) {
        l=base;
        l.courant[0]=(uint8_t)v;l.courant[1]=(uint8_t)(v>>8);
        assert(decoder(l).courant_disponible==(v<=4000 && v%4==0));
        l.reg1e=0;
        assert(decoder(l).courant_disponible==((v==0 || v>=58036) && v%4==0));
        l.soc[0]=(uint8_t)(v>>8);l.soc[1]=(uint8_t)v;
        assert(decoder(l).jauge_disponible==(v<=25600));
    }
    for (unsigned s=0;s<256;s++) for(unsigned f=0;f<256;f++) {
        l=base;l.reg1e=(uint8_t)s;l.reg1f=(uint8_t)f;
        m=decoder(l);
        if (f>=8 || f==7 || f==2) assert(m.etat==DEFAUT);
        if (m.etat>=PHASE_CC) assert((s==12 || s==20 || s==28) && f<7 && f!=1 && f!=2);
        if ((s&24)==0) assert(m.etat<PHASE_CC);
    }
    for(unsigned i=0;i<8;i++) {
        l=base;
        switch(i) {
        case 0:l.reg27=64;break;
        case 1:l.reg1d=0;break;
        case 2:l.reg26=0xc0;break;
        case 3:l.conversion_neuve=false;break;
        case 4:l.bq_valide=false;break;
        case 5:l.pack_confirme=false;break;
        case 6:l.reg16=0x81;break;
        case 7:l.reg16=0xb1;break;
        }
        assert(!decoder(l).courant_disponible);
    }
    l=base;l.reg1e=20;assert(decoder(l).etat==PHASE_CV);
    l.reg1e=28;assert(decoder(l).etat==PHASE_COMPLEMENT);
    l.reg1d|=2;assert(decoder(l).etat==DEFAUT);
    l=base;l.jauge_valide=false;assert(!decoder(l).jauge_disponible);
    l=base;l.age_ms=2001;
    assert(decoder(l).etat==INCONNU && !decoder(l).jauge_disponible);
    l.age_ms=2000;l.reg1f=3;l.reg1d=0x6c;
    assert(decoder(l).zone_ts==3 && decoder(l).limitations==0x2c);
    l=base;l.reg1e=0;l.reg1f=1;
    assert(decoder(l).etat==BATTERIE && decoder(l).zone_ts==1);
    l.reg1e=4;assert(decoder(l).etat==DEFAUT);
    for (unsigned v=0;v<65536;v++) {
        l=base;l.tension[0]=(uint8_t)(v>>8);l.tension[1]=(uint8_t)v;
        assert(decoder(l).jauge_disponible==(v>=32000 && v<=55680));
    }
    puts("OK : 65536 mots tension et péremption de la télémétrie.");
    puts("OK : 65536 mots courant dans les deux sens, 65536 mots SOC, 65536 couples état/défaut et cas ciblés.");
}
