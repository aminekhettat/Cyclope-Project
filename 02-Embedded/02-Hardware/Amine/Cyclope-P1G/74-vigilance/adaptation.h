#pragma once
#include "vigilance.h"
#include "alimentation.h"
#include <esp_timer.h>
#include <esp_random.h>
#if !CONFIG_SCCB_HARDWARE_I2C_PORT1
#error Reserver le controleur 1 au SCCB
#endif
namespace suivi {
Etat etat;
portMUX_TYPE verrou=portMUX_INITIALIZER_UNLOCKED;
struct Garde {
 Garde(){portENTER_CRITICAL(&verrou);}
 ~Garde(){portEXIT_CRITICAL(&verrou);}
};
uint32_t session;
bool ouvrir(){Garde g;return etat.ouvrir(esp_timer_get_time());}
void fermer(){Garde g;etat.fermer();}
bool recente(uint64_t photo){Garde g;return etat.recente(esp_timer_get_time(),photo);}
bool confirmer(uint64_t photo){Garde g;return etat.confirmer(esp_timer_get_time(),photo);}
uint32_t prochain(){Garde g;return etat.compteur+1;}
bool controle(){
 bool ok=pilote.surveiller(),pulse;
 {Garde g;pulse=etat.autoriser(esp_timer_get_time(),ok);ok=!etat.defaut;}
 if(!ok)return pilote.couper();
 if(pulse){digitalWrite(38,HIGH);delayMicroseconds(1000);digitalWrite(38,LOW);}
 return true;
}
bool demarrer(){
 pinMode(38,OUTPUT);digitalWrite(38,LOW);
 pinMode(39,OUTPUT);bus.reset(false);pinMode(42,INPUT);
 pinMode(11,OUTPUT);digitalWrite(11,LOW);
 pinMode(12,OUTPUT);digitalWrite(12,LOW);
 pinMode(13,OUTPUT);digitalWrite(13,HIGH);
 if(!Wire.begin(47,48,100000))return false;
 Wire.setTimeOut(10);
 if(!pilote.init())return false;
 for(int i=1;i<=5;i++){delay(10);if(!pilote.avancer())return false;}
 return controle();
}
}
