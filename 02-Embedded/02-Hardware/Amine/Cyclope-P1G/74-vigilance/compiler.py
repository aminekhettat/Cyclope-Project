import sys
from pathlib import Path
src=Path('../69-cadrage/compiler.py').read_text()
exec(src[:src.index('with tempfile.TemporaryDirectory()')].replace("=='Reserve'","=='Marge'"))
i=s.rindex('esp_err_t handleHttpsStream(')
avant=s[:i]
s=s[i:]
def changer(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
changer('  while (true)','  if(!suivi::ouvrir())return ESP_FAIL;\n  while (true)')
changer('//recadrage et encodage JPEG','''const uint64_t stamp=uint64_t(fb->timestamp.tv_sec)*1000000ULL+fb->timestamp.tv_usec;
    if(!suivi::recente(stamp)){esp_camera_fb_return(fb);delay(1);continue;}
    //recadrage et encodage JPEG''')
zone('char partHeader[128]','//envoi entete',r'''char partHeader[224];
    int taille=snprintf(partHeader,sizeof(partHeader),
        "--frame\r\nContent-Type: image/jpeg\r\nContent-Length: %u\r\n"
        "X-Session: %08lx\r\nX-Sequence: %lu\r\nX-Capture-Us: %llu\r\n\r\n",
        (unsigned)jpegLen,(unsigned long)suivi::session,
        (unsigned long)suivi::prochain(),(unsigned long long)stamp);
    if(taille<=0 || size_t(taille)>=sizeof(partHeader) || !suivi::recente(stamp)){
      jpeg_free_align(jpegOut);continue;
    }''')
changer('delay(cadre::pause','if(!suivi::confirmer(stamp)){ret=ESP_FAIL;break;}\n    delay(cadre::pause')
changer('  return ret;','  suivi::fermer();\n  return ret;')
zone('//Init Camera','//Init Serveur','''if(!suivi::demarrer() || !initCamera()){pilote.couper();return;}
  sensor_t *cap=esp_camera_sensor_get();
  if(!cap || cap->set_vflip(cap,1)!=0 || !suivi::controle()){pilote.couper();return;}
  ''')
zone('Serial.print("connexion wifi','void loop()', '''while(WiFi.status()!=WL_CONNECTED){
    if(!suivi::controle())return;
    delay(50);
  }
  suivi::session=esp_random();
  if(!startHttpsServer()){pilote.couper();return;}
}
''')
changer('server.handleClient();','suivi::controle(); delay(50);')
s='#include "adaptation.h"\n'+avant+s
power=Path('../70-sequence/BancSequence/BancSequence.ino').read_text().split('bool pret=')[0]
if "--double" in sys.argv:
 src=src.replace("PSRAM=opi,FlashSize=16M","PSRAM=opi,FlashSize=16M,PartitionScheme=app3M_fat9M_16MB")
exec(src[src.index('with tempfile.TemporaryDirectory()'):].replace("Path('cadre.h').read_bytes())","Path('../69-cadrage/cadre.h').read_bytes())"+"""
 (p/'alimentation.h').write_text(power)
 for f in ['adaptation.h','vigilance.h','../70-sequence/BancSequence/sequence.h']:
  (p/Path(f).name).write_bytes(Path(f).read_bytes())"""))
