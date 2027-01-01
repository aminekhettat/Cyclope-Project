#include "cible.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static uint16_t entries[199][2];
typedef struct {
    uint8_t reg[65536];
    unsigned op,fail,wrong,awake,stop;
    profil92 p;
} sim;
static sim s;
static bool ready(void *ptr){return ptr==&s&&!s.stop;}
static bool io(void){
    assert(!s.stop && (!s.fail||s.op<s.fail));
    return ++s.op!=s.fail;
}
static bool rd(void *ctx,uint16_t r,uint8_t *v){
    assert(ctx==&s);
    if(!io())return false;
    *v=s.reg[r];
    return true;
}
static bool wr(void *ctx,uint16_t r,uint8_t v){
    assert(ctx==&s);
    if(!io())return false;
    if(r==0x3008 && v==2){
        assert(s.reg[0x303b]==s.p.mult && s.reg[0x3824]==s.p.pdiv);
        assert(s.reg[0x303a]==0 && s.reg[0x303d]==0x30);
        assert(s.reg[0x460c]==0x22 && s.reg[0x303c]==0x11);
        ++s.awake;
    }
    s.reg[r]=v^(s.wrong==r?1:0);
    return true;
}
static bool waitms(void *ctx,unsigned ms){assert(ctx==&s && ms==10);return io();}
static void inhibit(void *ctx){assert(ctx==&s && !s.stop);s.stop++;}
static const ov91_bus bus={&s,ready,rd,wr,waitms,inhibit};
static ov91_status run(profil92 p,unsigned f,unsigned fail,unsigned wrong){
    memset(&s,0,sizeof s);
    s.p=p;s.fail=fail;s.wrong=wrong;
    s.reg[0x300a]=0x36;s.reg[0x300b]=0x60;s.reg[0x302c]=3;
    s.reg[0x303b]=27;s.reg[0x303c]=0x11;s.reg[0x303d]=0x30;
    s.reg[0x3824]=1;s.reg[0x460c]=0x20;
    return init92(&bus,(const uint16_t (*)[2])entries,199,f,p,true);
}
int main(int argc,char **argv){
    assert(argc==2);FILE *in=fopen(argv[1],"rb");assert(in);
    assert(fread(entries,1,sizeof entries,in)==sizeof entries);fclose(in);
    const profil92 profils[]={{160000000,8,30,10},{240000000,10,25,10},{240000000,10,24,8}};
    unsigned ok=0,bad=0;
    for(unsigned i=0;i<3;i++)for(unsigned f=1;f<=4;f++){
        profil92 p=profils[i];
        assert(run(p,f,0,0)==OV91_OK && s.awake==1 && !s.stop && s.reg[0x302c]==3+64*(f-1));
        unsigned n=s.op;ok++;
        for(unsigned j=1;j<=n;j++){
            assert(run(p,f,j,0)!=OV91_OK && s.op==j && s.stop==1);bad++;
        }
        const unsigned changed[]={0x3824,0x460c,0x303b};
        for(unsigned j=0;j<3;j++){
            assert(run(p,f,0,changed[j])!=OV91_OK && s.stop==1 && !s.awake);bad++;
        }

        assert(run(p,f,0,0)==OV91_OK);
        assert(confirmer92(&bus,p,f,true,true) && !s.stop);
        for(unsigned j=1;j<=8;j++){
            assert(run(p,f,0,0)==OV91_OK);
            s.fail=s.op+j;
            assert(!confirmer92(&bus,p,f,true,true)&&s.stop==1);bad++;
        }
        assert(run(p,f,0,0)==OV91_OK);
        s.reg[0x303b]=30;s.reg[0x3824]=10;
        assert(confirmer92(&bus,p,f,true,true)==(i==0) && s.stop==(i!=0));
    }
    assert(run((profil92){160000000,6,30,10},4,0,0)==OV91_REFUS&&!s.op);
    assert(run((profil92){240000000,10,30,10},4,0,0)==OV91_REFUS&&!s.op);
    printf("%u profils et forces, %u défauts interceptés, 2 profils refusés.\n",ok,bad);
}
