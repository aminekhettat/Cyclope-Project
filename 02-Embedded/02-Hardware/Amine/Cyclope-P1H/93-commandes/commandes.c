// Adaptateur pour le banc GEN3 seulement. Le superviseur H60 conserve RUN et KILL.
// L'appelant sérialise les accès et bloque la caméra à la moindre erreur.
#include "esp_camera.h"
#include "driver/gpio.h"
#include "driver/i2c_master.h"
#include "soc/gpio_sig_map.h"
#include "soc/io_mux_reg.h"
#include <stdbool.h>
#include <stdint.h>
#if !CONFIG_IDF_TARGET_ESP32S3 || !CONFIG_SCCB_HARDWARE_I2C_DRIVER_NEW || CONFIG_SCCB_CLK_FREQ != 100000
#error "Banc reserve au S3 avec SCCB natif nouvelle generation a 100 kHz"
#endif
#include <stddef.h>
#ifndef MOCK93
_Static_assert(offsetof(i2c_master_bus_config_t,flags)==28,"Revoir ABI du port I2C");
#endif
typedef struct { i2c_master_bus_handle_t bus; bool valide; } etat93;

static bool verifier93(gpio_num_t pin, unsigned signal){
    gpio_io_config_t m={0};
    if(gpio_get_io_config(pin,&m)!=ESP_OK) return false;
    return m.fun_sel==PIN_FUNC_GPIO && m.od && m.ie && !m.pu && !m.pd && !m.oe_inv && m.sig_out==signal &&
           (signal==SIG_GPIO_OUT_IDX ? m.oe : m.oe_ctrl_by_periph);
}
static bool preparer93(gpio_num_t pin,bool relache){
    gpio_config_t c={.pin_bit_mask=1ULL<<pin,.mode=GPIO_MODE_INPUT_OUTPUT_OD,
        .pull_up_en=GPIO_PULLUP_DISABLE,.pull_down_en=GPIO_PULLDOWN_DISABLE,
        .intr_type=GPIO_INTR_DISABLE};
    // Précondition physique : ligne en entrée ou en drain ouvert, RUN bas.
    gpio_io_config_t avant={0};
    if(gpio_get_io_config(pin,&avant)!=ESP_OK || (avant.oe && !avant.od)) return false;
    return gpio_od_enable(pin)==ESP_OK && gpio_set_level(pin,relache)==ESP_OK && gpio_config(&c)==ESP_OK &&
           verifier93(pin,SIG_GPIO_OUT_IDX);
}
bool controle93(etat93 *e){
    if(!e || !e->valide || !e->bus) return false;
    e->valide=verifier93(GPIO_NUM_12,SIG_GPIO_OUT_IDX) &&
              verifier93(GPIO_NUM_13,SIG_GPIO_OUT_IDX) &&
              verifier93(GPIO_NUM_14,I2CEXT1_SDA_OUT_IDX) &&
              verifier93(GPIO_NUM_21,I2CEXT1_SCL_OUT_IDX);
    return e->valide;
}
bool ouvrir93(etat93 *e,bool autorise,bool porte_fermee,bool port1_reserve){
    if(!autorise || !porte_fermee || !port1_reserve || !e || e->bus || e->valide)
        return false;
    if(!preparer93(GPIO_NUM_12,false) || !preparer93(GPIO_NUM_13,true) ||
       !preparer93(GPIO_NUM_14,true) || !preparer93(GPIO_NUM_21,true)) return false;
    i2c_master_bus_config_t c={.i2c_port=I2C_NUM_1,.sda_io_num=GPIO_NUM_14,
        .scl_io_num=GPIO_NUM_21,.clk_source=I2C_CLK_SRC_DEFAULT,.glitch_ignore_cnt=7,
        .flags.enable_internal_pullup=0};
    if(i2c_new_master_bus(&c,&e->bus)!=ESP_OK) return false;
    e->valide=true;
    return controle93(e);
}
// Appeler uniquement à l'étape correspondante du séquenceur. Un 1 libère le drain.
bool niveau93(etat93 *e,bool resetb_libre,bool pwdn_libre){
    if(!controle93(e) || (resetb_libre && pwdn_libre)) return false;
    gpio_num_t a=resetb_libre ? GPIO_NUM_13:GPIO_NUM_12;
    gpio_num_t b=resetb_libre ? GPIO_NUM_12:GPIO_NUM_13;
    if(gpio_set_level(a,0)!=ESP_OK || gpio_set_level(b,resetb_libre||pwdn_libre)!=ESP_OK){
        e->valide=false;return false;
    }
    return controle93(e);
}
bool config93(etat93 *e,camera_config_t *c,bool profil_h92){
    if(!profil_h92 || !c || !controle93(e) || c->pixel_format!=PIXFORMAT_JPEG ||
       c->frame_size!=FRAMESIZE_XGA || (c->xclk_freq_hz!=20000000 && c->xclk_freq_hz!=24000000))
        return false;
    c->pin_reset=-1;c->pin_pwdn=-1;
    c->pin_sccb_sda=-1;c->pin_sccb_scl=-1;c->sccb_i2c_port=I2C_NUM_1;
    c->pin_xclk=11;c->pin_pclk=8;c->pin_href=9;c->pin_vsync=10;
    c->pin_d0=4;c->pin_d1=5;c->pin_d2=6;c->pin_d3=7;
    c->pin_d4=15;c->pin_d5=16;c->pin_d6=17;c->pin_d7=18;
    return true;
}
// Laisser le bus réservé entre deux captures. Démontage uniquement sur banc isolé.
bool fermer93(etat93 *e,bool capteur_isole,bool pilote_retire){
    if(!e || !e->bus || !capteur_isole || !pilote_retire) return false;
    e->valide=false;
    if(i2c_del_master_bus(e->bus)!=ESP_OK) return false;
    e->bus=NULL;
    return preparer93(GPIO_NUM_14,true) && preparer93(GPIO_NUM_21,true);
}
