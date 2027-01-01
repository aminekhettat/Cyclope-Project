// Banc hôte. Les registres sont simulés, sans pilote physique.
#include <stdbool.h>
#include <stddef.h>
#include <assert.h>
#include <stdio.h>
#define CONFIG_IDF_TARGET_ESP32S3 1
#define CONFIG_SCCB_HARDWARE_I2C_DRIVER_NEW 1
#define CONFIG_SCCB_CLK_FREQ 100000
enum {ESP_OK=0,GPIO_PULLUP_DISABLE=0,GPIO_PULLDOWN_DISABLE=0,GPIO_INTR_DISABLE=0,
 GPIO_NUM_12=12,GPIO_NUM_13,GPIO_NUM_14,GPIO_NUM_21=21,PIN_FUNC_GPIO=1,
 I2C_NUM_1=1,I2C_CLK_SRC_DEFAULT,GPIO_MODE_INPUT_OUTPUT_OD,PIXFORMAT_JPEG,FRAMESIZE_XGA,
 I2CEXT1_SCL_OUT_IDX=91,I2CEXT1_SDA_OUT_IDX=92,SIG_GPIO_OUT_IDX=256};
typedef int gpio_num_t;
typedef void *i2c_master_bus_handle_t;
typedef struct {int i2c_port,sda_io_num,scl_io_num,clk_source,glitch_ignore_cnt;
 struct {int enable_internal_pullup;} flags;} i2c_master_bus_config_t;
typedef struct {int pin_bit_mask,mode,pull_up_en,pull_down_en,intr_type;} gpio_config_t;
typedef struct {unsigned sig_out;int od,ie,pu,pd,oe_inv,oe,oe_ctrl_by_periph,fun_sel;} gpio_io_config_t;
typedef struct {int pixel_format,frame_size,xclk_freq_hz,pin_reset,pin_pwdn,pin_sccb_sda,
 pin_sccb_scl,sccb_i2c_port,pin_xclk,pin_pclk,pin_href,pin_vsync,pin_d0,pin_d1,pin_d2,
 pin_d3,pin_d4,pin_d5,pin_d6,pin_d7;} camera_config_t;
static gpio_io_config_t io[22];
static int calls,fail,pins[]={12,13,14,21},level[22];
#define STEP if(++calls==fail)return -1
static int gpio_get_io_config(int p,gpio_io_config_t *m){STEP;*m=io[p];return 0;}
static int gpio_od_enable(int p){STEP;io[p].od=1;return 0;}
static int gpio_set_level(int p,int v){
 STEP;assert(io[p].od);level[p]=v;assert(!(level[12]&&level[13]));return 0;
}
static int gpio_config(const gpio_config_t *c){
 STEP;assert(c->mode==GPIO_MODE_INPUT_OUTPUT_OD&&!c->pull_up_en&&!c->pull_down_en);
 int p=__builtin_ctz(c->pin_bit_mask);
 io[p]=(gpio_io_config_t){.od=1,.ie=1,.oe=1,.fun_sel=1,.sig_out=SIG_GPIO_OUT_IDX};
 return 0;
}
static int i2c_new_master_bus(const i2c_master_bus_config_t *c,void **b){
 STEP;assert(c->i2c_port==1&&c->sda_io_num==14&&c->scl_io_num==21&&!c->flags.enable_internal_pullup);
 io[14].sig_out=I2CEXT1_SDA_OUT_IDX;io[21].sig_out=I2CEXT1_SCL_OUT_IDX;
 io[14].oe_ctrl_by_periph=io[21].oe_ctrl_by_periph=1;*b=io;return 0;
}
static int i2c_del_master_bus(void *b){STEP;assert(b==io);return 0;}
#define MOCK93
#include "commandes.c"
static bool cycle(int n){
 calls=0;fail=n;
 for(int i=0;i<4;i++){io[pins[i]]=(gpio_io_config_t){0};level[pins[i]]=0;}
 etat93 e={0};
 assert(!ouvrir93(&e,0,1,1)&&!ouvrir93(&e,1,0,1)&&!ouvrir93(&e,1,1,0)&&calls==0);
 if(!ouvrir93(&e,1,1,1))return false;
 assert(!ouvrir93(&e,1,1,1)&&!level[12]&&level[13]);
 camera_config_t c={.pixel_format=PIXFORMAT_JPEG,.frame_size=FRAMESIZE_XGA,.xclk_freq_hz=20000000};
 assert(!config93(&e,&c,0));
 for(int f=20;f<=24;f+=4){
  c.xclk_freq_hz=f*1000000;
  if(!config93(&e,&c,1))return false;
  assert(c.pin_reset==-1&&c.pin_pwdn==-1&&c.pin_sccb_sda==-1&&c.pin_sccb_scl==-1&&c.sccb_i2c_port==1);
  assert(c.pin_xclk==11&&c.pin_pclk==8&&c.pin_href==9&&c.pin_vsync==10&&c.pin_d0==4&&c.pin_d1==5&&
   c.pin_d2==6&&c.pin_d3==7&&c.pin_d4==15&&c.pin_d5==16&&c.pin_d6==17&&c.pin_d7==18);
 }
 if(!niveau93(&e,0,0)||!niveau93(&e,1,0))return false;
 assert(level[12]&&!level[13]);
 if(!niveau93(&e,0,1))return false;
 assert(!level[12]&&level[13]&&!fermer93(&e,0,1)&&!fermer93(&e,1,0));
 return fermer93(&e,1,1)&&!e.bus&&!e.valide;
}
int main(void){
 assert(cycle(0));int total=calls;
 for(int i=1;i<=total;i++)assert(!cycle(i));
 fail=0;
 for(int k=0;k<4;k++){
  int p=pins[k];
  for(int j=0;j<8;j++){
   etat93 e={0};assert(ouvrir93(&e,1,1,1));
   assert(!niveau93(&e,1,1));
   gpio_io_config_t *m=io+p;
   int *bad[]={&m->od,&m->ie,&m->pu,&m->pd,&m->oe_inv,&m->fun_sel,
      k<2?&m->oe:&m->oe_ctrl_by_periph};
   if(j==7)m->sig_out++;else *bad[j]^=1;
   assert(!controle93(&e)&&!e.valide&&!niveau93(&e,1,0));
   io[p]=(gpio_io_config_t){0};
  }
  io[p]=(gpio_io_config_t){.oe=1};etat93 e={0};assert(!ouvrir93(&e,1,1,1));
  io[p]=(gpio_io_config_t){0};
 }
 printf("2 profils, %d erreurs API, 32 corruptions et 4 sorties actives refusées\n",total);
}
