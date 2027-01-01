#include "axp_observation.hpp"
#include <cassert>
#include <cstdio>
using namespace cyclope;
int main() {
    Snapshot s{0x28,0x24,6,4,0x0a,4,16,6,0x13,0x88,0,0x80,8,4,11,0x15,3,0xe6,true,true,true};
    auto o = observe(s);
    assert(o.indication==Indication::Unknown && o.iinlim_ma==1500 && o.vindpm_mv==4360);
    assert(o.vbus_raw==5000 && o.adc_usable && o.vbus_poweron && o.vbus_poweroff);
    s.r01=3+32;
    assert(observe(s).indication==Indication::Charging);
    s.r01=4;
    assert(observe(s).indication==Indication::Terminated);
    for(unsigned i=0;i<256;++i) {
        auto q=s;
        q.r4a=i;
        assert((observe(q).indication==Indication::CheckFault)==bool(i&0xc7));
        q=s; q.r48=i;
        assert((observe(q).indication==Indication::CheckFault)==bool(i&47));
        q=s; q.r49=i;
        assert(observe(q).indication==Indication::Terminated && observe(q).irq_usb==(i&0xc0));
        q=s; q.r38=i;
        assert(observe(q).adc_usable==(i<32));
        q=s; q.r16=i;
        assert(observe(q).profile_alert==((i&7)>5));
    }
    for(unsigned bit=0;bit<10;++bit) {
        auto q=s;
        switch(bit) {
            case 0:q.r50=16;break; case 1:q.r50=0;break; case 2:q.r62=0;break;
            case 3:q.r62=17;break; case 4:q.r63=5;break; case 5:q.r63=25;break;
            case 6:q.r64=4;break; case 7:q.r67=0;break;
            case 8:q.r30=4;break; case 9:q.r62=5;break;
        }
        assert(observe(q).indication==Indication::CheckFault);
    }
    unsigned count[7]={};
    for(unsigned i=0;i<65536;++i) {
        auto q=s; q.r00=i>>8; q.r01=i&255;
        const auto v=observe(q);
        ++count[static_cast<unsigned>(v.indication)];
        if(v.indication==Indication::Terminated)
            assert((q.r00&43)==40 && (q.r01&111)==4);
        if(v.indication==Indication::Charging)
            assert((q.r00&40)==40 && (q.r01&96)==32 && (q.r01&7)<4);
        q.stable=false;
        assert(observe(q).indication==Indication::Unknown && !observe(q).adc_usable);
        q.stable=true; q.complete=false;
        assert(observe(q).indication==Indication::Unknown && !observe(q).adc_usable);
    }
    for(auto n:count) std::printf("%u ",n);
    std::puts("états 00h/01h, ordre de l’énumération");
}
