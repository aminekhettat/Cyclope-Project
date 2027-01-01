#ifndef CYCLOPE_H92_H
#define CYCLOPE_H92_H
#include "../91-force/force.h"
// Pour banc JPEG XGA, sans changement de cadence pendant la capture.
typedef struct {
    uint32_t source_hz;
    uint8_t div, mult, pdiv;
} profil92;
static inline bool coherent92(profil92 p){
    return (p.source_hz==160000000 && p.div==8 && p.mult==30 && p.pdiv==10)
        || (p.source_hz==240000000 && p.div==10 &&
            ((p.mult==25 && p.pdiv==10) || (p.mult==24 && p.pdiv==8)));
}
typedef struct { const ov91_bus *bus; profil92 profil; bool pret; } contexte92;
static inline bool lire92(contexte92 *c,uint16_t reg,uint8_t val,uint8_t mask){
    uint8_t v;
    return ov91_read(c->bus,reg,&v) && (v&mask)==val;
}
// Ces masques préservent les bits hors fréquence de la table 2-6.
static inline bool pll92(contexte92 *c,bool appliquer){
    const ov91_bus *b=c->bus;
    const uint16_t regs[]={0x3824,0x460c,0x303d,0x303c,0x303b,0x303a};
    const uint8_t masks[]={31,2,0x37,15,31,128};
    const uint8_t values[]={c->profil.pdiv,2,0x30,1,c->profil.mult,0};
    for(size_t i=0;i<6;i++){
        uint8_t prev;
        if(appliquer){
            if(!ov91_read(b,regs[i],&prev)) return false;
            uint8_t val=(prev&~masks[i])|values[i];
            if(val!=prev && (!b->ready(b->ctx) || !b->write8(b->ctx,regs[i],val))) return false;
            if(!lire92(c,regs[i],val,0xff)) return false;
        }else if(!lire92(c,regs[i],values[i],masks[i])) return false;
    }
    return true;
}
static inline bool ecrire92(void *ptr,uint16_t r,uint8_t v){
    contexte92 *c=(contexte92 *)ptr;
    const ov91_bus *b=c->bus;
    if(r==0x3008 && v==2){
        if(!lire92(c,r,0x40,0xc0) || !pll92(c,true) ||
           !lire92(c,r,0x40,0xc0) || !pll92(c,false)) return false;
        c->pret=true;
    }
    return b->ready(b->ctx) && b->write8(b->ctx,r,v);
}
static inline bool pret92(void *ptr){
    const ov91_bus *b=((contexte92 *)ptr)->bus;
    return b->ready(b->ctx);
}
static inline bool lecture92(void *ptr,uint16_t r,uint8_t *v){
    const ov91_bus *b=((contexte92 *)ptr)->bus;
    return b->read8(b->ctx,r,v);
}
static inline bool attente92(void *ptr,unsigned ms){
    const ov91_bus *b=((contexte92 *)ptr)->bus;
    return b->wait_ms(b->ctx,ms);
}
static inline void stop92(void *ptr){
    const ov91_bus *b=((contexte92 *)ptr)->bus;
    b->inhibit(b->ctx);
}
static inline ov91_status init92(const ov91_bus *b,const uint16_t (*table)[2],size_t n,
                                  unsigned force,profil92 profil,bool accord){
    if(!accord || !coherent92(profil) || !b || !b->ready || !b->write8 || !b->read8 ||
       !b->wait_ms || !b->inhibit) return OV91_REFUS;
    contexte92 c={b,profil,false};
    const ov91_bus proxy={&c,pret92,lecture92,ecrire92,attente92,stop92};
    ov91_status result=ov91_start(&proxy,table,n,force,accord);
    if(result==OV91_OK && (!c.pret || !pll92(&c,false))){
        stop92(&c);
        return OV91_IO;
    }
    return result;
}
// En JPEG XGA remplace la reprogrammation générique de set_framesize.
// Contrôler aussi après set_pixformat avant toute autorisation de capture.
static inline bool confirmer92(const ov91_bus *b,profil92 p,unsigned force,
                               bool jpeg_xga,bool xclk_lue){
    if(!b || !b->ready || !b->read8 || !b->inhibit) return false;
    contexte92 c={b,p,false};
    if(!jpeg_xga || !xclk_lue || !coherent92(p) || force<1 || force>4 ||
       !lire92(&c,0x3008,0,0xc0) || !lire92(&c,0x302c,3+64*(force-1),255) ||
       !pll92(&c,false)){
        b->inhibit(b->ctx);
        return false;
    }
    return true;
}
#endif
