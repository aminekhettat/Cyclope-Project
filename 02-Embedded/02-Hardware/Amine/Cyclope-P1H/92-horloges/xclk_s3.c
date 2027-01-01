// Banc de validation S3 uniquement, sous exclusion mutuelle du pilote LCD_CAM.
// Garder RUN bas, RESETB bas et le capteur en veille pendant la configuration.
#include "esp_clk_tree.h"
#include "hal/cam_ll.h"
#include "cible.h"
bool xclk92(profil92 p,bool autorise,bool porte_fermee,bool pll_verrouillee){
    if(!autorise || !porte_fermee || !pll_verrouillee || !coherent92(p)) return false;
    lcd_cam_dev_t *dev=CAM_LL_GET_HW(0);
    if(dev->cam_ctrl1.cam_start) return false;
    cam_clock_source_t src=p.source_hz==240000000 ? CAM_CLK_SRC_PLL240M : CAM_CLK_SRC_PLL160M;
    uint32_t hz=0;
    if(esp_clk_tree_src_get_freq_hz((soc_module_clk_t)src,ESP_CLK_TREE_SRC_FREQ_PRECISION_EXACT,&hz)!=ESP_OK ||
       hz!=p.source_hz) return false;
    cam_ll_set_group_clock_coeff(0,p.div,0,0);
    cam_ll_select_clk_src(0,src);
    dev->cam_ctrl.cam_update=1;
    const unsigned sel=p.source_hz==240000000 ? 2 : 3;
    return dev->cam_ctrl.cam_clk_sel==sel && dev->cam_ctrl.cam_clkm_div_num==p.div &&
           !dev->cam_ctrl.cam_clkm_div_a && !dev->cam_ctrl.cam_clkm_div_b;
}
