// Banc isolé sur charges fictives. Aucun capteur ni pack.
#include <Arduino.h>
#include <Wire.h>
#include "sequence.h"
#ifndef CONFIG_IDF_TARGET_ESP32S3
#error ESP32-S3 uniquement
#endif
struct Bus {
 void reset(bool libre){digitalWrite(39,libre?HIGH:LOW);}
 void attendre(){delay(10);}
 bool sain(){return digitalRead(42)==HIGH;}
 bool lire(uint8_t reg,uint8_t& x){
  Wire.beginTransmission(camera70::adresse);
  if(Wire.write(reg)!=1){Wire.endTransmission();return false;}
  if(Wire.endTransmission(false)!=0 ||
     Wire.requestFrom(camera70::adresse,size_t(1),true)!=1)return false;
  int v=Wire.read();if(v<0)return false;x=uint8_t(v);return true;
 }
 bool ecrire(uint8_t reg,uint8_t x){
  Wire.beginTransmission(camera70::adresse);
  if(Wire.write(reg)!=1 || Wire.write(x)!=1){Wire.endTransmission();return false;}
  return Wire.endTransmission()==0;
 }
} bus;
camera70::Sequence<Bus> pilote(bus);
bool pret=false,termine=false;
void setup(){
 pinMode(39,OUTPUT);bus.reset(false);
 pinMode(42,INPUT);
 pinMode(11,OUTPUT);digitalWrite(11,LOW);
 pinMode(12,OUTPUT);digitalWrite(12,LOW);
 pinMode(13,OUTPUT);digitalWrite(13,HIGH);
 Serial.begin(115200);
 pret=Wire.begin(47,48,100000);
 if(pret)Wire.setTimeOut(10);
}
void loop(){
 if(!pret || termine || Serial.available()==0){delay(10);return;}
 if(Serial.read()!='T')return;
 termine=true;
 bool ok=pilote.init();
 for(unsigned i=1;ok && i<sizeof(camera70::etapes);++i){
  delay(10);ok=pilote.avancer();
  if(ok && i==5)for(int j=0;j<10 && ok;++j){delay(10);ok=pilote.surveiller();}
 }
 delay(10);pilote.couper();
 Serial.println(ok?"Cycle effectue, controler les traces":"Defaut, reset demande");
}
