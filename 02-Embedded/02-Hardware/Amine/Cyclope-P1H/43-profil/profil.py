"""Lecture hors ligne de relevés AXP2101. Aucun accès au matériel."""
import csv,sys,re

CLES='10 12 16 18 20 22 24 25 27 30 50 52 53 54 55 56 57 58 61 62 63 64 67 68 69 80 90 91'.split()
def charger(f):
 d={}
 with open(f,encoding='utf-8-sig',newline='') as h:
  r=csv.reader(h,delimiter=';')
  if next(r,None)!=['registre_hex','valeur_hex']:raise ValueError('en-tête incorrect')
  for i,t in enumerate(r,2):
   if len(t)!=2 or not all(re.fullmatch('[0-9A-Fa-f]{2}',v) for v in t):raise ValueError(f'ligne {i}, deux octets hexadécimaux requis')
   k,v=[s.upper() for s in t]
   if k in d or k not in CLES:raise ValueError(f'ligne {i}, registre répété ou hors liste')
   d[k]=int(v,16)
 if set(d)!=set(CLES):raise ValueError('registres manquants '+','.join(sorted(set(CLES)-set(d))))
 return d
def analyse(d):
 def b(k,m):return d[k]&m
 def dec(k,m,t):return t[b(k,m)] if b(k,m)<len(t) else None
 alerts=[]
 def risque(cond,msg):
  if cond:alerts.append(msg)
 cc=dec('62',31,list(range(0,201,25))+list(range(300,1001,100)))
 pre=dec('61',15,list(range(0,201,25)))
 term=dec('63',15,list(range(0,201,25)))
 cv=dec('64',7,[5000,4000,4100,4200,4350,4400])
 ilim=dec('16',7,[100,500,900,1000,1500,2000])
 it=dec('50',3,[20,40,50,60])
 froid=d['54']*32
 chaud=d['55']*2
 causes_externes=b('20',0x1e)
 risque(not b('12',8),'SYS non garanti à l’arrêt sur batterie seule pour un verrou alimenté par SYS')
 risque(b('10',8),'redémarrage par PWROK activé')
 risque(b('22',7)!=6,'arrêt long sans redémarrage ou protection thermique non confirmé')
 risque(b('27',3)!=3,'appui natif de marche différent de 2 s')
 risque(causes_externes,'cause de marche autre que le bouton observée, voir 20h')
 risque(b('20',32),'mode EN observé, vérifier le profil de commande')
 risque(b('18',10)!=10,'charge batterie ou jauge désactivée')
 risque(b('18',4),'charge de pile auxiliaire activée')
 risque(b('50',16),'TS sans action sur la charge')
 risque(not b('50',12) or not b('30',2),'source TS ou acquisition TS désactivée')
 risque(it!=50,'courant de polarisation différent du modèle H43')
 risque(froid<=chaud or chaud<=275 or froid>=901 or chaud>=456 or froid<=582,'fenêtre de charge incompatible avec les bornes exploratoires MF55 H43')
 risque(froid-16*d['52']<=chaud+4*d['53'],'fenêtre de reprise TS incohérente selon les hystérésis supposées')
 risque(not b('63',16) or not term,'terminaison absente ou indéterminée')
 risque(not pre or not cc or (term or 0)>= (cc or 0),'courants de charge à vérifier ou code réservé')
 risque(cv!=4200,'consigne distincte de 4,2 V ou réservée')
 risque(b('67',68)!=68,'temporisation de sécurité désactivée')
 risque(not b('68',1),'détection batterie désactivée')
 risque(b('69',7)!=1,'option RGB autonome de type A non confirmée')
 risque(b('80',31) or d['90'] or b('91',1),'sorties DCDC ou LDO actives, vérifier toute la séquence')
 risque(ilim is None,'code de limitation USB réservé')
 return dict(ON_ms=dec('27',3,[128,512,1000,2000]),OFF_s=4+2*(b('27',12)>>2),
  seuil_24_mV=2600+100*b('24',7),PWROK_ms=dec('25',3,[8,16,32,64]),controle_PWROK=bool(b('25',16)),
  source_20_hex=f"{d['20']:02X}",BATFET_actif_a_l_arret_sur_batterie=bool(b('12',8)),ILIM_mA=ilim,
  precharge_mA=pre,charge_mA=cc,terminaison_mA=term,CV_mV=cv,TS_uA=it,
  TS_mode=b('50',12)>>2,JEITA=bool(b('58',1)),froid_mV=froid,chaud_mV=chaud,
  froid_usage_mV=d['56']*32,chaud_usage_mV=d['57']*2,alertes=alerts,
  decision='BLOCAGE' if alerts else 'MESURES ET JUSTIFICATIFS REQUIS')
if __name__=='__main__':
 import json
 if len(sys.argv)!=2:sys.exit('usage python3 profil.py releve.csv')
 try:out=analyse(charger(sys.argv[1]))
 except (ValueError,OSError) as exc:sys.exit('RELEVÉ INEXPLOITABLE — '+str(exc))
 print(json.dumps(out,ensure_ascii=False,indent=2))
 sys.exit(2 if out['alertes'] else 3)
