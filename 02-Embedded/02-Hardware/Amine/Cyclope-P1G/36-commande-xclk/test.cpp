// Simuler seulement le protocole et les retours API du programme de banc.
#include <cassert>
#include <cstdint>
#include <string>
using namespace std;
struct Port {
 string data;
 void begin(int) {}
 void println(const char*) {}
 template<class... T> void printf(const char*,T...) {}
 int available(){return data.size();}
 char read(){char c=data.front();data.erase(0,1);return c;}
} Serial;
uint32_t t, hz, duty;
int capability,fail;
constexpr int INPUT=0,ESP_OK=0,GPIO_NUM_11=11,GPIO_DRIVE_CAP_0=0,GPIO_DRIVE_CAP_1=1,GPIO_DRIVE_CAP_2=2,GPIO_DRIVE_CAP_3=3,GPIO_DRIVE_CAP_MAX=4;
using gpio_num_t=int;using gpio_drive_cap_t=int;
uint32_t millis(){return t;}
void delay(int dt){t+=dt;}
bool input;
void pinMode(int p,int mode){assert(p==11&&mode==INPUT);input=true;}
bool ledcAttach(int p,int f,int bits){
 assert(p==11&&f==20000000&&bits==1);if(fail==1)return false;
 input=false;hz=f;return true;
}
bool ledcDetach(int p){assert(p==11);return true;}
bool ledcWrite(int p,int d){assert(p==11);duty=d;return fail!=4||!d;}
int ledcRead(int){return fail==6?0:duty;}
int ledcReadFreq(int){return fail==5?0:hz;}
int gpio_set_drive_capability(int p,int d){
 assert(p==11&&d>=0&&d<=3);capability=d;return fail==2?1:0;
}
int gpio_get_drive_capability(int p,int *d){
 assert(p==11);*d=fail==3?4:capability;return fail==7?1:0;
}
#include "BancXCLK/BancXCLK.ino"
void feed(string s){Serial.data=s;while(Serial.available())loop();}
void off(){assert(!attached&&input&&!duty);}
int main(){
 setup();off();
 feed("X4\nX10\nX\n0\n x2\r\n");off();
 for(int i=0;i<4;i++){
  t=UINT32_MAX-2000;
  feed("X"+to_string(i)+"\r\n");assert(attached&&capability==i&&duty==1);
  feed("X3\n");assert(capability==i);
  t=started+4999;loop();assert(attached);loop();off();
 }
 feed("X2\nS\n");off();
 for(fail=1;fail<=7;fail++){feed("X1\n");off();}
}
