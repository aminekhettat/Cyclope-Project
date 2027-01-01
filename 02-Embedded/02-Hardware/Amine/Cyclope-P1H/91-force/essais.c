#include "force.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static uint16_t t[199][2];
static struct {
    uint8_t reg[65536];
    unsigned n,fail,timeout,alter,reads,wake,index;
    bool stopped,inhibited;
} s;
static bool ready(void *p){(void)p;return !s.timeout||s.timeout>s.n;}
static bool io(void){
    assert(!s.stopped);
    s.stopped=(++s.n==s.fail);
    return !s.stopped;
}
static bool rd(void *p,uint16_t r,uint8_t *v){
    (void)p;if(!io())return false;
    *v=s.reg[r];
    if(++s.reads==s.alter)*v^=(r==0x3008 ? 0x40:0x80);
    return true;
}
static bool wr(void *p,uint16_t r,uint8_t v){
    (void)p;if(!io())return false;
    assert(t[s.index][0]==r);
    if(r!=0x302c)assert(t[s.index][1]==v);
    else assert((v&63)==3 && s.reg[0x3008]==0x42);
    s.index++;
    if(r==0x3008&&v==2)s.wake++;
    s.reg[r]=v;
    return true;
}
static bool waitms(void *p,unsigned ms){
    (void)p;if(!io())return false;
    assert(ms==10 && s.index==1);
    s.index++;return true;
}
static void init(void){
    memset(&s,0,sizeof s);
    s.reg[0x300a]=0x36;s.reg[0x300b]=0x60;s.reg[0x302c]=3;
}
static void inhibit(void *p){(void)p;assert(!s.inhibited);s.inhibited=true;}
static const ov91_bus b={NULL,ready,rd,wr,waitms,inhibit};
static ov91_status run(unsigned f){
    ov91_status v=ov91_start(&b,(const uint16_t (*)[2])t,199,f,true);
    assert(s.inhibited==(v!=OV91_OK && v!=OV91_REFUS));
    return v;
}
int main(int argc,char **argv){
    assert(argc==2);FILE *in=fopen(argv[1],"rb");assert(in);
    assert(fread(t,1,sizeof t,in)==sizeof t && fgetc(in)==EOF);fclose(in);
    unsigned total=0;
    for(unsigned f=1;f<=4;f++){
        init();assert(run(f)==OV91_OK);
        assert(s.wake==1 && s.index==198 && s.reg[0x302c]==3+64*(f-1));
        unsigned n=s.n,reads=s.reads;
        for(unsigned j=1;j<=n;j++){
            init();s.fail=j;assert(run(f)==OV91_IO&&s.n==j);
            init();s.timeout=j;assert(run(f)==OV91_IO&&s.n==j);
            total+=2;
        }
        for(unsigned j=1;j<=reads;j++){
            init();s.alter=j;assert(run(f)!=OV91_OK);
            assert(s.wake==(j==reads));total++;
        }
        for(unsigned j=0;j<64;j++)if(j!=3){
            init();s.reg[0x302c]=j;assert(run(f)==OV91_BITS && s.wake==0);total++;
        }
        printf("%u× cible 0x%02X, %u opérations dont %u lectures et une attente\n",f,3+64*(f-1),n,reads);
    }
    init();assert(run(0)==OV91_REFUS && run(5)==OV91_REFUS);
    assert(ov91_start(&b,(const uint16_t (*)[2])t,199,1,false)==OV91_REFUS);
    t[65][1]=3;assert(run(1)==OV91_TABLE && s.n==0);
    printf("%u défauts et 4 refus de configuration contrôlés\n",total);
}
