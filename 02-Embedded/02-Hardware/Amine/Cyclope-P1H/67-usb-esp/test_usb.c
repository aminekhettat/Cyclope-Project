#include "usb_budget.h"
#include <assert.h>
#include <stdio.h>
static cy_usb_inputs valid = {CY_USB_APPLICATION_OTG,true,true,true,true,true,500,442};
static void post(cy_usb_state *s, cy_usb_event e) {
    cy_usb_update(s,e,s->epoch,&valid);
}
int main(void) {
    unsigned cases = 0, grants = 0;
    for (unsigned mask=0; mask<512; ++mask) {
        for (unsigned mode=0; mode<3; ++mode) {
            for (unsigned ma=0; ma<=600; ma+=100) {
                cy_usb_state s={1,mask&1,mask&2,mask&4,mask&8};
                cy_usb_inputs in={mode,mask&16,mask&32,mask&64,mask&128,mask&256,ma,442};
                bool on = cy_usb_pc_allow(&s,&in);
                assert(on==(mask==501 && mode==CY_USB_APPLICATION_OTG && ma==500));
                ++cases;
                grants+=on;
            }
        }
    }
    assert(grants==1);
    printf("matrice;%u;%u\n",cases,grants);
    for (int ev=CY_USB_DETACH; ev<=CY_USB_TIMEOUT; ++ev) {
        cy_usb_state s={0};
        post(&s,CY_USB_ATTACH);
        post(&s,CY_USB_SOF);
        assert(!cy_usb_pc_allow(&s,&valid));
        post(&s,CY_USB_CONFIGURED);
        assert(cy_usb_pc_allow(&s,&valid));
        uint32_t old=s.epoch;
        post(&s,ev);
        if (ev==CY_USB_DETACH || ev==CY_USB_RESET || ev==CY_USB_UNCONFIGURED ||
            ev==CY_USB_SUSPEND || ev==CY_USB_FAULT || ev==CY_USB_TIMEOUT) {
            assert(!cy_usb_pc_allow(&s,&valid));
            post(&s,CY_USB_ATTACH);
            post(&s,CY_USB_RESUME);
            cy_usb_update(&s,CY_USB_CONFIGURED,old,&valid);
            assert(!cy_usb_pc_allow(&s,&valid));
            post(&s,CY_USB_CONFIGURED);
            assert(cy_usb_pc_allow(&s,&valid)==(ev!=CY_USB_FAULT && ev!=CY_USB_TIMEOUT));
        }
    }
    for (int fault=0; fault<9; ++fault) {
        cy_usb_state s={0};
        cy_usb_inputs in=valid;
        post(&s,CY_USB_ATTACH);
        post(&s,CY_USB_CONFIGURED);
        switch (fault) {
        case 0:in.vbus_valid=false;break;
        case 1:in.awake=false;break;
        case 2:in.protection_ok=false;break;
        case 3:in.watchdog_ok=false;break;
        case 4:in.host_configured=false;break;
        case 5:in.path=CY_USB_ROM_JTAG;break;
        case 6:in.worst_case_ma=0;break;
        case 7:in.worst_case_ma=501;break;
        case 8:in.configured_ma=100;break;
        }
        assert(!cy_usb_pc_allow(&s,&in));
        cy_usb_update(&s,CY_USB_SOF,s.epoch,&in);
        assert(!cy_usb_pc_allow(&s,&valid));
    }
    cy_usb_state s={.epoch=UINT32_MAX};
    post(&s,CY_USB_ATTACH);
    assert(s.fault && !cy_usb_pc_allow(&s,&valid));
    puts("événements;10;OK\npertes;9;OK\ndébordement;1;OK");
}
