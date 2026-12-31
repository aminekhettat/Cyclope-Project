"""Variante de banc du lot 105, sans modifier la branche de production."""
from pathlib import Path
src=Path('../105-chronometrage/compiler.py').read_text()
i=src.index(' exec(code[code.index')
src=src[:i]+''' zone('  const int CROP_W = 640;', '//Flux video HTTPS', r"""
  *jpegOut=nullptr;
  *jpegLen=0;
  if(!fb || !fb->buf || fb->len<4 || fb->len>2097152)return false;
  const size_t capacite=min(size_t(819200),size_t(2*fb->len+2048));
  auto *buffer=(uint8_t*)jpeg_calloc_align(capacite,16);
  if(!buffer)return false;
  size_t taille=0;
  if(!carre::couper(fb->buf,fb->len,buffer,capacite,taille)){
    jpeg_free_align(buffer);
    return false;
  }
  *jpegOut=buffer;
  *jpegLen=taille;
  return true;
}
""")
 s='#include "carre.h"\\n'+s
 assert 'jpeg_enc_process(' not in s and 'carre::couper(' in s
'''+src[i:]
src=src.replace("here/'chrono.h'","here/'../105-chronometrage/chrono.h'").replace(" (p/'chrono105.h').write_bytes"," (p/'carre.h').write_bytes((here/'carre.h').read_bytes())\\n (p/'chrono105.h').write_bytes")
exec(src)
