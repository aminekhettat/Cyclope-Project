// Banc P1G-54 isolé. Ne jamais lancer en parallèle du pilote de commandes.
#include <Arduino.h>
#include <Wire.h>
#include "lecture.h"
#ifndef CONFIG_IDF_TARGET_ESP32S3
#error ESP32-S3 uniquement
#endif
struct Bus {
  bool pgHaut() { return digitalRead(cyclope::pgPin)==HIGH; }
  bool lire(uint8_t adr,uint8_t reg,uint8_t* dst,uint8_t n) {
    Wire.beginTransmission(adr);
    if (Wire.write(reg)!=1) { Wire.endTransmission(); return false; }
    if (Wire.endTransmission(false)!=0 || Wire.requestFrom(adr,size_t(n),true)!=n)
      return false;
    for (unsigned i=0;i<n;++i) {
      int v=Wire.read();
      if (v<0) return false;
      dst[i]=uint8_t(v);
    }
    return true;
  }
} bus;
cyclope::Filtre filtre;
bool pret=false;
void setup() {
  Serial.begin(115200);
  pinMode(cyclope::pgPin,INPUT);
  pinMode(cyclope::resetPin,OUTPUT);
  digitalWrite(cyclope::resetPin,LOW);
  delay(10);
  pret=Wire.begin(cyclope::sda,cyclope::scl,100000);
  if (pret) {
    Wire.setTimeOut(25);
    digitalWrite(cyclope::resetPin,HIGH);
    delay(10);
  }
}
void loop() {
  cyclope::Mesure m=pret ? cyclope::lire(bus) : cyclope::Mesure{};
  const auto e=filtre.actualiser(m.etat,millis());
  Serial.print(cyclope::message(e));
  if (m.jauge)
    Serial.printf(" | %u mV | %u.%02u %%\n",unsigned(m.millivolts),unsigned(m.centiemes/100),unsigned(m.centiemes%100));
  else Serial.println(" | Jauge indisponible");
  delay(1000);
}
