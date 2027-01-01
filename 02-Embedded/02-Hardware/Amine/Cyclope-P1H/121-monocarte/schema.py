from net import *
import json
root=uid('root')
def path(r):return '/'+root+'/'+uid('f'+str(page[r]))
def fx(h=1.27):return f'(effects(font(size {h} {h})))'
def prop(k,v,x,y,hide=False):return f'(property "{k}" "{v}"(at {x} {y} 0)(effects(font(size 1.27 1.27))'+('(hide yes)' if hide else '')+'))'
def title(n,t):
 return f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{root if not n else uid("doc"+str(n))}")(paper "A3")(title_block(title "{n:02d}   /   {t}")(date "2027-01-01")(rev "H121")(company "BLIND SYSTEMS   •   CYCLOPE GEN3")(comment 1 "PROTOTYPE   /   NE PAS ALIMENTER  ·  J2 À CONTRÔLER"))'
def label(t,x,y,size=2):
 return f'(text "{t}"(at {x} {y} 0)(effects(font(size {size} {size}))(justify left bottom))(uuid "{uid(t+str(x)+str(y))}"))'
def style():return '(stroke(width 0.254)(type default))'
def line(points):
 return '(polyline(pts'+''.join(f'(xy {x} {y})' for x,y in points)+')'+style()+'(fill(type none)))'
def draw(r,x,y):
 val,mp,c,fp=parts[r]
 large=len(pins[r])>2
 top=8.89 if large else 4.5
 width=22.86 if large else 6.35
 half=(len(pins[r])+1)//2
 sym=r+'_121'
 g='';ph='';objects=''
 if large:g=f'(rectangle(start -17.78 2.54)(end 17.78 {-5.08*(half-1)-2.54}){style()}(fill(type background)))'
 elif r.startswith('C'):
  for u in (-.6,.6):g+=line([(u,-2.3),(u,2.3)])
  width=5.68
 elif r.startswith('TP'):
  g='(circle(center 0 0)(radius 1.27)'+style()+'(fill(type none)))'
 elif r.startswith('D'):
  g=line([(-1.27,1.8),(-1.27,-1.8)])+line([(1.27,1.8),(-1.27,0),(1.27,-1.8),(1.27,1.8)])
 elif r.startswith('SW'):
  g=line([(-1.27,0),(1.27,1.8)])+line([(1.27,0),(1.27,.45)])
 elif r.startswith('L'):
  g=line([(-1.27,0),(-.9,1),(-.45,0),(0,1),(.45,0),(.9,1),(1.27,0)])
 else:g='(rectangle(start -1.27 1.1)(end 1.27 -1.1)'+style()+'(fill(type none)))'
 for j,(num,(name,typ,v)) in enumerate(pins[r].items()):
  side=-1 if j<half else 1;dy=round((j if side<0 else len(pins[r])-1-j)*5.08,3)
  a=0 if side<0 else 180
  offset=22.86 if large else 6.35
  plen=5.75 if r.startswith('C') else 5.08
  g+=f'(pin {typ} line(at {side*offset} {-dy} {a})(length {plen})(name "{name}" {fx(1.05)})(number "{num}" {fx(1)}))'
  ph+=f'(pin "{num}"(uuid "{uid(r+"pin"+num)}"))'
  px=round(x+side*offset,3);py=round(y+dy,3);ex=round(px+side*3.81,3)
  if v=='NC':
   objects+=f'(no_connect(at {px} {py})(uuid "{uid(r+"nc"+num)}"))';continue
  objects+=f'(wire(pts(xy {px} {py})(xy {ex} {py}))(stroke(width 0)(type default))(uuid "{uid(r+"w"+num)}"))'
  objects+=f'(global_label "{v}"(shape bidirectional)(at {ex} {py} {180-a})(effects(font(size 1.05 1.05))(justify {"right" if side<0 else "left"}))(uuid "{uid(r+"lab"+num)}"))'
 meta='(pin_names(offset 1))' if large else '(pin_numbers hide)(pin_names hide)'
 lib=f'(symbol "BS:{sym}"{meta}(in_bom yes)(on_board yes)'+prop('Reference',r,0,9)+prop('Value',val,0,5)+f'(symbol "{sym}_1_1"{g}))'
 it=f'(symbol(lib_id "BS:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(dnp {"yes" if r=="R33" else "no"})(uuid "{uid(r)}")'
 it+=prop('Reference',r,x,y-top)+prop('Value',val,x,y-5.08 if large else y+4.5,r.startswith('TP'))+prop('Footprint',fp,x,y,True)+prop('LCSC',c,x,y,True)+prop('MPN',mp,x,y,True)+ph
 return lib,objects+it+f'(instances(project "Cyclope"(path "{path(r)}"(reference "{r}")(unit 1)))))'
summary=title(0,'Index fonctionnel')+'(lib_symbols)'+label('CYCLOPE    /    GEN 3      •      MONOCARTE H121',20,24,3.8)+label('ESP32-S3-WROOM-1-N16R8     /     AXP2101     /     OV3660      •      4 couches    ·    1 mm',20,36)
library=[]
notes=['USB 5 V sans PD. Vérifier la limitation de courant, la surtension et la capacité effective.','Pack 1S protégé avec sonde. Vérifier le profil usine, PWROK et les sorties inutilisées.','SYS vers 3,3 V. Réduire les boucles LX1 et LX2. Relever les creux sous charge radio.','PG et surveillance de EN en drain ouvert. TP4 est réservé à la mesure.','GPIO3 est une broche de strapping. Confirmer ADC_A à froid. GPIO35 à 37 réservés.','B1 sur PWRON. B2 partage RX. R33 non montée en usage normal. LED de charge sous VRTC.','Mesurer AL1 et AL2 avant fermeture. Valider les retours hors tension et la temporisation.','Autorisation caméra à deux fronts. Une perte de rail aval reste à qualifier.','Rappels sur DOVDD uniquement. Mesurer XCLK et RESETB directement au capteur.','Attention H117. Vérifier physiquement les 24 contacts avant alimentation. OE sur RESETB.']
for n,t in enumerate(titles,1):
 x=23+190*((n-1)%2);y=54+36*((n-1)//2)
 summary+=f'(sheet(at {x} {y})(size 168 26)(stroke(width .3)(type default))(fill(color 0 0 0 0))(uuid "{uid("f"+str(n))}")'+prop('Sheetname',f'{n:02d}   /   {t}',x+84,y+9)+prop('Sheetfile',f'F{n:02d}.kicad_sch',x+84,y+18)+f'(instances(project "Cyclope"(path "/{root}"(page "{n+1}")))))'
 refs=sorted((r for r in page if page[r]==n),key=lambda r:(-len(pins[r]),key(r)))
 lib='';body=label(f'{n:02d}     /     {t}',17,19,3.1)+label(notes[n-1],17,29,1.6)
 cols=[43.18]*4
 for r in refs:
  col=min(range(4),key=cols.__getitem__);x=round(58.42+col*100.33,2);y=round(cols[col],2)
  l,it=draw(r,x,y);lib+=l;library.append(l.replace('symbol "BS:', 'symbol "'));body+=it
  cols[col]+=max(22.86,5.08*((len(pins[r])-1)//2)+25.4)
 if n==7:
  from flag import source
  ll,bb=source(uid,path('U153'));lib+=ll;library.append(ll.replace('symbol "BS:', 'symbol "'));body+=bb+label('Alimentation V33 via D481',320,248,1.3)
 assert max(cols)<275
 (out/f'F{n:02d}.kicad_sch').write_text(title(n,t)+'(lib_symbols'+lib+')'+body+')')
(out/'Cyclope.kicad_sch').write_text(summary+label('ÉTUDE   /   Valider le brochage de J2 et le profil de charge avant tout essai électrique.',23,249,2)+f'(sheet_instances(path "/"(page "1"))))')
(out/'BS.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+''.join(library)+')')
(out/'sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "BS")(type "KiCad")(uri "${KIPRJMOD}/BS.kicad_sym")(options "")(descr "")))')
pro=json.loads((E/'P1A.kicad_pro').read_text());pro['meta']['filename']='Cyclope.kicad_pro'
(out/'Cyclope.kicad_pro').write_text(json.dumps(pro,indent=2))
