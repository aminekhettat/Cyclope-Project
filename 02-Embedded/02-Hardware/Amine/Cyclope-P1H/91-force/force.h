#ifndef CYCLOPE_OV3660_FORCE_H
#define CYCLOPE_OV3660_FORCE_H
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Pour essai hors production. Interface des callbacks bornée par un délai global.
typedef struct {
    void *ctx;
    bool (*ready)(void *);
    bool (*read8)(void *,uint16_t,uint8_t *);
    bool (*write8)(void *,uint16_t,uint8_t);
    bool (*wait_ms)(void *,unsigned);
    void (*inhibit)(void *);
} ov91_bus;
typedef enum { OV91_OK, OV91_REFUS, OV91_TABLE, OV91_IO, OV91_ID,
               OV91_ETAT, OV91_BITS, OV91_FORCE } ov91_status;

static inline bool ov91_read(const ov91_bus *b, uint16_t r, uint8_t *v){
    return b->ready(b->ctx) && b->read8(b->ctx,r,v) && b->ready(b->ctx);
}
// Un seul cycle complet par réglage. Sur échec le banc doit rejoindre RESETB.
// Exiger la table de référence contrôlée hors cible par table.py.
static inline ov91_status ov91_apply(const ov91_bus *b,const uint16_t (*t)[2],
                                    size_t count,unsigned force,bool authorized){
    if (!authorized || !b || !t || !b->ready || !b->write8 || !b->read8 ||
        !b->wait_ms || force<1 || force>4) return OV91_REFUS;
    if (count!=199 || t[198][0]!=0 || t[198][1]!=0) return OV91_TABLE;
    for(size_t i=0;i<198;i++){
        uint16_t r=t[i][0], v=t[i][1];
        if (!r || (r!=0xffff && v>255)) return OV91_TABLE;
        if ((i==0 || i==3 || i==65)!=(r==0x3008) ||
            (i==6)!=(r==0x302c) || (i==1)!=(r==0xffff)) return OV91_TABLE;
    }
    if (t[0][1]!=0x82 || t[1][1]!=10 || t[3][1]!=0x42 || t[6][1]!=0xc3 ||
        t[65][1]!=2 || t[4][0]!=0x3017 || t[5][0]!=0x3018 ||
        t[4][1]!=255 || t[5][1]!=255) return OV91_TABLE;
    uint8_t h,l;
    if(!ov91_read(b,0x300a,&h)||!ov91_read(b,0x300b,&l)) return OV91_IO;
    if(h!=0x36 || l!=0x60) return OV91_ID;
    const uint8_t target=(uint8_t)(((force-1)<<6)|3);
    for(size_t i=0;i<198;i++){
        const uint16_t r=t[i][0];
        if(i==6 || i==65){
            if(!ov91_read(b,0x3008,&h)||!ov91_read(b,0x302c,&l)) return OV91_IO;
            if((h&0xc0)!=0x40) return OV91_ETAT;
            if(i==6){
                uint8_t second;
                if(!ov91_read(b,0x302c,&second)) return OV91_IO;
                if(second!=l) return OV91_FORCE;
            }
            if((l&0x3f)!=(target&0x3f)) return OV91_BITS;
            if(i==65 && l!=target) return OV91_FORCE;
        }
        if(!b->ready(b->ctx)) return OV91_IO;
        if(r==0xffff){
            if(!b->wait_ms(b->ctx,t[i][1])) return OV91_IO;
        }else if(!b->write8(b->ctx,r,i==6 ? target : (uint8_t)t[i][1])) return OV91_IO;
        if(i==6){
            if(!ov91_read(b,0x302c,&l)) return OV91_IO;
            if(l!=target) return OV91_FORCE;
        }
    }
    if(!ov91_read(b,0x302c,&l)) return OV91_IO;
    return l==target ? OV91_OK : OV91_FORCE;
}
// Appel non bloquant vers le chemin matériel autorisé, jamais via le bus défaillant.
static inline ov91_status ov91_start(const ov91_bus *b,const uint16_t (*t)[2],
                                    size_t count,unsigned force,bool authorized){
    if (!authorized || !b || !b->inhibit) return OV91_REFUS;
    const ov91_status result=ov91_apply(b,t,count,force,authorized);
    if(result!=OV91_OK && result!=OV91_REFUS) b->inhibit(b->ctx);
    return result;
}
#endif
