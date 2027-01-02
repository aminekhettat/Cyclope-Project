"""Criblage IPC-2152 H156 et pertes locales, sans prolonger les courbes."""
from charges import *
import numpy as np
import ast
def arrays():
 code=ast.parse(Path('../156-distribution/thermique.py').read_text())
 return {node.targets[0].id:ast.literal_eval(node.value) for node in code.body if isinstance(node,ast.Assign)}
data=arrays()
def ipc(s,i):
 if not 5<=s<=100:return None,None,'hors abaque'
 lim=[np.interp(s,data['S'],data[n]) for n in ('I10','I20','I30','I45')]
 return lim[0],lim[0]-i,next((lab for lab,a in zip(['<=10','10-20','20-30','30-45'],lim) if i<=a),'>45')
def need(i):
 if i>data['I10'][-1]:return None
 return float(np.interp(i,data['I10'],data['S']))
def pulse(i,s,ms):
 # Énergie à résistivité 70 °C fixée, cuivre 8960 kg/m³ et 385 J/kg/K.
 return (i/(s*.0254**2*1e-6))**2*1.724e-8*1.1965*ms*.001/(8960*385)
fab=sys.argv[1]
table=read('Courants-'+fab)
passage={(r['Net'],r['Port']):float(r['Continu_mil2']) for r in read('Passages') if r['Hypothese']==fab}
conv=next(r for r in read('../156-distribution/Conversion') if r['Revision']=='156' and r['Profil']=='H07')
verdict=[];sens=[]
for (n,p),r in routes.items():
 R=matrix(fab,n)[p][p]*1196.5
 rows=[q for q in table if q['Net']==n and q['Port']==p and q['Cu_C']=='70']
 if n.startswith('LX'):
  rows=[dict(Coin='Banc',Profil='H07',USB_A='0',Moy_A=conv['imoyl'],Eff_A=conv['ieffl'],Pic_A=conv['bobine'],Duree_pic_ms='',Cycle_ms='',Chute_simultanee_mV=R*float(conv['bobine']))]
 worst=max(rows,key=lambda t:float(t['Eff_A']))
 peak=max(rows,key=lambda t:float(t['Pic_A']))
 drop=max(rows,key=lambda t:float(t['Chute_simultanee_mV']))
 normal=max((q for q in rows if q['Profil'] in ('Capture_TX','Charge_active','Charge_seule') and q['Coin'] in ('Chaud','Bas')),key=lambda t:float(t['Eff_A']),default=None)
 def name(q):return '/'.join([q['Profil'],q['Coin'],q['USB_A']])
 eff=float(worst['Eff_A']);pic=float(peak['Pic_A'])
 s=passage[n,p]
 lim,res,dt=ipc(s,eff)
 d=need(eff)
 primary='Hors domaine' if lim is None else ('Dépassement du filtre' if res<0 else 'Réserve conditionnelle')
 if n.startswith('LX'):primary='Impulsion seule'
 verdict.append([fab,n,p,r['Source'],r['Charge'],name(worst),float(worst['Moy_A']),eff,name(peak),pic,peak['Duree_pic_ms'],peak['Cycle_ms'],R,name(drop),float(drop['Chute_simultanee_mV']),R*eff**2,s,lim,res,dt,d,primary,name(normal) if normal else '',normal['Eff_A'] if normal else '',lim-float(normal['Eff_A']) if normal and lim else None])
 for q in rows:
  rms=float(q['Eff_A']);pk=float(q['Pic_A'])
  l,margin,cls=ipc(s,rms)
  sens.append([fab,n,p,name(q),s,rms,pk,*[q[k] for k in ('Duree_pic_ms','Cycle_ms')],l,margin,cls,need(rms),pulse(pk,s,.1) if n.startswith('LX') or q['Duree_pic_ms']=='0.1' else None])
write('Verdict-'+fab,'Fab Net Port Source Charge Cas_eff Moy_A Eff_A Cas_pic Pic_A Duree_pic_ms Cycle_ms R70_mOhm Cas_chute Chute_max_mV P_propre_mW Passage_mil2 I10_A Marge10_A Classe_K Section10_mil2 Verdict Cas_service Eff_service_A Marge_service_A',verdict)
write('Chaleur-'+fab,'Fab Net Port Cas Section_mil2 Eff_A Pic_A Duree_pic_ms Cycle_ms I10_A Marge10_A Classe_K Section10_mil2 Adiabatique100us_K',sens)
# Courants signés des tubes sous toutes les excitations simultanées.
by=defaultdict(list)
for n in steps:
 f=source(fab,n)+'-Tubes'
 if not Path(f+'.csv').exists():continue
 t=read(f);z=matrix(fab,n)
 keys=list(z)
 mat=np.array([float(r['I_par_A']) for r in t]).reshape(len(keys),-1)
 count=mat.shape[1]
 assert all(r['Port']==keys[i//count] and int(r['Index'])*3+int(r['Etage'])==i%count for i,r in enumerate(t))
 by[n]=(keys,mat,t[:count])
reports=[]
for key,seq in scenarios(fab):
 if key[2]!=70:continue
 for n,(keys,mat,meta) in by.items():
  values=np.array([[c[n].get(i,0) for i in keys] for _,c,*_ in seq])@mat
  w=np.array([r[0] for r in seq])/200
  rms=np.sqrt(w@(values**2))
  i=int(rms.argmax());j=int(abs(values).max(axis=0).argmax());r=meta[i]
  sec=float(r['Perimetre_mm'])*.60*.015/.0254**2
  loss=sum(u*u*float(v['R_mOhm'])*1.1965 for u,v in zip(rms,meta))
  reports.append([*key,n,r['X_mm'],r['Y_mm'],r['Etage'],rms[i],np.max(abs(values[:,j])),meta[j]['Index'],sec,loss,float(r['R_mOhm'])*rms[i]**2*1.1965])
write('Vias-'+fab,'Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A Net X_RMS Y_RMS Etage RMS_max_A Pic_max_A Index_pic Section_RMS_mil2 Ensemble_mW Etage_mW',reports)
print(fab,len(verdict),len(sens),len(reports))
for v in verdict:
 if v[1] in ('BAT','VSYS','USB5','VBUS','LX1'):print(v[1],v[2],*map(lambda a:round(a,4) if a is not None else '-',[v[7],v[12],v[16],v[18],v[23] and float(v[23]) or None]))
