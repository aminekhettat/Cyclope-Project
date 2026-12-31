"""Adapter l'essai 74 en mémoire, garder le blocage de démarrage et le watchdog."""
import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../74-vigilance')
try:
 code=Path('compiler.py').read_text()
 sys.argv.append('--double')
 exec(code[:code.index("exec(src[src.index('with tempfile")])
 def edit(a,b):
  global s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 edit('if(!suivi::ouvrir())','banc105::Mesure precedent{};\n  if(!suivi::ouvrir())')
 edit('const uint32_t debut=millis();','const uint32_t debut=millis();\n    const uint64_t t0=esp_timer_get_time();')
 edit('const uint64_t stamp=', 'const uint64_t t1=esp_timer_get_time();\n    const uint64_t stamp=')
 edit('char partHeader[224];','const uint64_t t2=esp_timer_get_time();\n    char partHeader[384];')
 edit('taille<=0 || size_t(taille)>=sizeof(partHeader)','!precedent.joindre(partHeader,sizeof(partHeader),taille)')
 edit('if(!suivi::confirmer(stamp))','const uint64_t t3=esp_timer_get_time();\n    if(!suivi::confirmer(stamp))')
 edit('delay(cadre::pause','precedent={t0,stamp,t1,t2,t3,suivi::prochain()-1,uint32_t(jpegLen)};\n    delay(cadre::pause')
 s='#include "chrono105.h"\n'+s
 assert s.count('if(!banc69)')==2 and 'volatile bool banc69=false;' in s
 assert 'delay(cadre::pause(debut,millis(),200))' in s
 assert 'config.fb_count = 1;' in s and 'CAMERA_GRAB_WHEN_EMPTY' in s
 exec(code[code.index("exec(src[src.index('with tempfile"):].replace(" (p/'alimentation.h')"," (p/'chrono105.h').write_bytes((here/'chrono.h').read_bytes())\n (p/'alimentation.h')"))
finally:
 os.chdir(here)
