#include <cassert>
#include "rappel_s3.cpp"
static constexpr int attendu[]={4,5,6,7,15,16,17,18,8,9,10};
static int panne=-1,phase=0,pos=0;
static bool activer;
static int observer(int pin,int op){
    assert(pos<11&&pin==attendu[pos]&&op==phase);
    bool echec=3*pos+phase==panne;
    if(echec||phase==2){++pos;phase=0;}else ++phase;
    return echec ? 1:ESP_OK;
}
int gpio_set_direction(int p,int m){assert(m==GPIO_MODE_INPUT);return observer(p,0);}
int gpio_pullup_dis(int p){return observer(p,1);}
int gpio_pulldown_en(int p){assert(activer);return observer(p,2);}
int gpio_pulldown_dis(int p){assert(!activer);return observer(p,2);}
int main(){
    for(int sens=0;sens<2;sens++){
        activer=sens;
        for(int cas=0;cas<3;cas++){
            pos=0;
            assert(cyclope::rappel_video(activer,cas&1,cas&2)==0xffff&&pos==0);
        }
        for(panne=-1;panne<33;panne++){
            pos=0;
            const auto code=cyclope::rappel_video(activer,true,true);
            assert(code==(panne<0?0:1u<<(panne/3))&&pos==11&&phase==0);
        }
    }
}
