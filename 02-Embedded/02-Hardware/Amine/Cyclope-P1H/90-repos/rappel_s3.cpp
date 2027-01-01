// Banc uniquement. Capture et périphérique DVP arrêtés, ESP en entrée.
// À exclure avec un traducteur à maintien. Aucun GPIO de commande dans la liste.
#include "driver/gpio.h"
#include <cstdint>
namespace cyclope {
static constexpr gpio_num_t video[]={
    GPIO_NUM_4,GPIO_NUM_5,GPIO_NUM_6,GPIO_NUM_7,
    GPIO_NUM_15,GPIO_NUM_16,GPIO_NUM_17,GPIO_NUM_18,
    GPIO_NUM_8,GPIO_NUM_9,GPIO_NUM_10
};
// Un bit par D0..D7, PCLK, HREF, VSYNC. Retour non nul à journaliser.
uint16_t rappel_video(bool repos, bool direct_valide, bool acquisition_arretee){
    if (!direct_valide || !acquisition_arretee) return 0xffff;
    uint16_t erreurs=0;
    for(unsigned i=0;i<sizeof(video)/sizeof(video[0]);i++){
        auto pin=video[i];
        if (gpio_set_direction(pin,GPIO_MODE_INPUT)!=ESP_OK ||
            gpio_pullup_dis(pin)!=ESP_OK ||
            (repos ? gpio_pulldown_en(pin) : gpio_pulldown_dis(pin))!=ESP_OK)
            erreurs |= (1u<<i);
    }
    return erreurs;
}
}
