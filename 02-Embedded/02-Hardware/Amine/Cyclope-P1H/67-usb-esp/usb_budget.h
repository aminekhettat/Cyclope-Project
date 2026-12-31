#ifndef CYCLOPE_USB_BUDGET_H
#define CYCLOPE_USB_BUDGET_H
#include <stdbool.h>
#include <stdint.h>
/* Fonction de référence H67, limitée à la permission PC. Aucun accès GPIO. */
typedef enum {
    CY_USB_UNKNOWN, CY_USB_ROM_JTAG, CY_USB_APPLICATION_OTG
} cy_usb_path;
typedef enum {
    CY_USB_DETACH, CY_USB_ATTACH, CY_USB_RESET, CY_USB_CONFIGURED,
    CY_USB_SUSPEND, CY_USB_RESUME, CY_USB_UNCONFIGURED, CY_USB_FAULT,
    CY_USB_SOF, CY_USB_TIMEOUT
} cy_usb_event;
typedef struct {
    uint32_t epoch;
    bool attached;
    bool suspended;
    bool claimed;
    bool fault;
} cy_usb_state;
typedef struct {
    cy_usb_path path;
    bool vbus_valid;
    bool protection_ok;
    bool host_configured;
    bool awake;
    bool watchdog_ok;
    uint16_t configured_ma;
    uint16_t worst_case_ma;
} cy_usb_inputs;
void cy_usb_update(cy_usb_state *s, cy_usb_event ev, uint32_t epoch,
                   const cy_usb_inputs *in);
bool cy_usb_pc_allow(const cy_usb_state *s, const cy_usb_inputs *in);
#endif
