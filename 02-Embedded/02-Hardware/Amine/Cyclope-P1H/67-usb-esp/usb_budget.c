#include "usb_budget.h"
static bool qualified(const cy_usb_inputs *in) {
    return in->path == CY_USB_APPLICATION_OTG && in->vbus_valid &&
           in->protection_ok && in->host_configured && in->awake &&
           in->watchdog_ok && in->worst_case_ma > 0 &&
           in->worst_case_ma <= in->configured_ma && in->configured_ma <= 500;
}
bool cy_usb_pc_allow(const cy_usb_state *s, const cy_usb_inputs *in) {
    return s->attached && !s->fault && !s->suspended && s->claimed &&
           qualified(in);
}
/* Toute révocation change la génération, y compris si l'événement est tardif.
   Les événements permissifs portent le numéro capturé à leur émission. */
void cy_usb_update(cy_usb_state *s, cy_usb_event ev, uint32_t epoch,
                   const cy_usb_inputs *in) {
    if (!in->protection_ok || !in->watchdog_ok || ev == CY_USB_FAULT ||
        ev == CY_USB_TIMEOUT || s->epoch == UINT32_MAX) {
        s->fault = true;
    }
    if (s->fault || !in->vbus_valid || ev == CY_USB_DETACH) {
        s->attached = false;
        s->suspended = false;
        s->claimed = false;
        if (s->epoch < UINT32_MAX) ++s->epoch;
        return;
    }
    if (ev == CY_USB_RESET || ev == CY_USB_UNCONFIGURED || ev == CY_USB_SUSPEND) {
        ++s->epoch;
        s->claimed = false;
        s->suspended = ev == CY_USB_SUSPEND;
        return;
    }
    if (!qualified(in) && s->claimed) {
        s->claimed = false;
        ++s->epoch;
        return;
    }
    if (epoch != s->epoch) return;
    switch (ev) {
    case CY_USB_ATTACH:
        if (!s->attached) {
            s->attached = true;
            s->suspended = false;
            s->claimed = false;
            ++s->epoch;
        }
        break;
    case CY_USB_RESUME:
        if (s->suspended) {
            s->suspended = false;
            s->claimed = false;
            ++s->epoch;
        }
        break;
    case CY_USB_CONFIGURED:
        s->claimed = s->attached && !s->suspended && qualified(in);
        break;
    case CY_USB_SOF:
        break;
    default:
        s->claimed = false;
        s->fault = true;
        break;
    }
}
