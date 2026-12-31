// Coupon 56 avec rappels externes de 2,2 kOhm sur un ESP32-S3 de banc isolé.
#include <Arduino.h>
#include <Wire.h>
#include "jauge.h"
#ifndef CONFIG_IDF_TARGET_ESP32S3
#error ESP32-S3 uniquement
#endif
struct Bus {
  bool mot(uint8_t registre,uint16_t& valeur) {
    delayMicroseconds(100);
    Wire.beginTransmission(bq56::adresse);
    if (Wire.write(registre)!=1) { Wire.endTransmission(); return false; }
    if (Wire.endTransmission(false)!=0 ||
        Wire.requestFrom(bq56::adresse,size_t(2),true)!=2) return false;
    int a=Wire.read(), b=Wire.read();
    if (a<0 || b<0) return false;
    valeur=uint16_t(a+256*b);
    return true;
  }
} bus;
bool pret=false;
bq56::Filtre filtre;
void setup() {
  Serial.begin(115200);
  pret=Wire.begin(47,48,100000);
  if (pret) Wire.setTimeOut(100);
  delay(1500);
}
void loop() {
  auto m=pret ? bq56::mesurer(bus) : bq56::Mesure{};
  auto etat=filtre.lire(m,millis());
  if (m.lu) Serial.printf("Brut %04X | %u mV | %ld mA | %u %% | ",
      unsigned(m.flags),unsigned(m.mv),long(m.ma),unsigned(m.soc));
  switch (etat) {
    case bq56::Etat::entrant: Serial.println("Courant moyen entrant"); break;
    case bq56::Etat::sortant: Serial.println("Courant moyen sortant"); break;
    case bq56::Etat::incertain: Serial.println("Sens à confirmer"); break;
    default: Serial.println("Mesure non qualifiée"); break;
  }
  delay(1100);
}
