from pathlib import Path
import csv,re,subprocess
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
assert len(lire('Thermique'))==128 and len(lire('Masse'))==9
assert len(lire('Registre'))==249 and sum(r['Fonction']=='F3' for r in lire('Registre'))==127
assert len(lire('../175-nappe/Correspondance'))==24
assert len(lire('../230-fabricabilite/Ecarts'))==96
assert '2.70381474721' in Path('../229-coincidence/Pause.txt').read_text()
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
assert not subprocess.check_output(['git','diff','--name-only','b6ee286','--','../154-chgled','../155-serigraphie','../156-distribution/Angle'])
print('Contrôles des tables, liens et originaux terminés')
t=lire('../232-courant/Synthese')
assert len(t)==54 and len(set((r['Fab'],r['Net'],r['Port']) for r in t))==54
for n in ('J','P'):
 assert {(r['Net'],r['Port']) for r in t if r['Fab']==n}=={(r['Net'],r['Port']) for r in lire('../223-led/Trajets')}
 assert len(lire('../232-courant/Marges-'+n))==85
assert sum(r['Fab']=='J' and r['Verdict']=='Hors domaine' for r in t)==13
assert sum(float(r['Jeu_mm'])<.15 for r in lire('../230-fabricabilite/Masque'))==73
assert len(lire('../233-boucles/Boucles'))==19 and len(lire('../233-boucles/Banques'))==56
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
c=lire('../234-partage/Commun')
assert len(c)==500 and len(lire('../234-partage/Repartition'))==200
assert all(abs(float(r['I_USB_A'])-float(r['I_S1_droite_A'])-float(r['I_S1_gauche_A']))<1e-7 for r in c)
assert len(lire('../234-partage/Seuils'))==24
q=lire('../235-coupes/Coupes')
assert len(q)==16 and sum(r['Mode']=='Active' and float(r['Marge_A'])<0 for r in q)==6
assert all(float(r['Marge_A'])<0 for r in q if r['Net']=='VBUS')
cam=lire('../236-marge-io/Essais')
assert len(cam)==24 and len(lire('../236-marge-io/Seuils'))==4
assert any(r['Fab']=='J' and r['U151_mOhm']=='0' and r['Branche_mOhm']=='20' and r['TX']=='0' and float(r['Garde_IO_uV'])<0 for r in cam)
assert len(lire('../237-placements/Comparaison'))==10
assert len(lire('../237-placements/Boucles'))==5
assert len(lire('../237-placements/Phases'))==200
p=lire('../238-druid/Profils')
assert len(p)==8 and all(int(t['Projet'])==96 and t['ERC']==t['Ouverts']==t['Parite']=='0' for t in p)
assert all((int(t['JLCPCB']),int(t['PCBWay']))==((964,730) if t['Copie'] in ['A','B'] else (966,732)) for t in p)
assert len(lire('../238-druid/Anneaux'))==69
assert all(t['Parties_In1']=='1' for t in lire('../238-druid/Audit'))
a=lire('../238-druid/Assemblage')
assert len(a)==8 and {t['Carte'] for t in a}=={t['Copie'] for t in p}
assert all(t['CMS']==t['Positions']=='135' and not (t['Absents'] or t['En_trop']) for t in a)
assert all(int(t['Sous150um'])==(74 if t['Carte'] in ('H237-B','H237-D') else 73) for t in a)
assert len(lire('../238-druid/Boucles'))==4 and len(lire('../238-druid/Comparaison'))==8
f=lire('../238-druid/Phases')
assert len(f)==160
for carte in ('H227','A','B','C'):
 for fab in ('J','P'):
  for net in ('VSYS','AVDD','DVDD','DOVDD','V33'):
   lot=[v for v in f if (v['Carte'],v['Fab'],v['Net'])==(carte,fab,net)]
   assert len({v['Phase'] for v in lot})==4 and sum(float(v['Duree_ms']) for v in lot)==200
   assert all(abs(float(v['Aller_mV'])+float(v['Retour_mV'])-float(v['Somme_mV']))<2e-8 for v in lot)
d=lire('../236-marge-io/Decouplage')
assert len(d)==44 and len({(t['Fab'],t['Fraction'],t['Point']) for t in d})==44
assert all(float(t['Garde_uV'])<0 for t in d if t['Point']=='bas')
b=lire('../236-marge-io/CaptureJ-bref')
assert len(b)==2 and all(abs(float(t['Ecart_uV']))<5 for t in b)
assert sum(t['Phase']=='bref' for t in lire('../236-marge-io/CaptureJ-partiel'))==6
assert len(lire('../239-seuils/Frontiere'))==864 and len(lire('../239-seuils/AvantTX'))==864
assert len(lire('../239-seuils/Capture'))==576
t=lire('../239-seuils/Observations')
assert len(t)==1728 and sum(int(v['Coupure']) for v in t)==1055 and not any(int(v['Reactivation']) for v in t)
assert sum(float(v['IO_V'])<2.705 for v in lire('../239-seuils/Capture'))==497
q=lire('../240-contact/Masse')
assert len(q)==10 and min(float(t['Total18_g']) for t in q)>50
assert len(lire('../240-contact/Cycles'))==144 and len(lire('../240-contact/Cadence'))==288
assert len(lire('../240-contact/Franchissement'))==16
e=lire('../240-contact/Evacuation')
assert len(e)==32 and all(abs(float(t['W'])-float(t['Plafond_W'])-float(t['Deficit_W']))<2e-8 for t in e)
assert all(float(t['Deficit_W'])>.16 for t in e if t['Amb_C']=='35')
t=lire('../241-images/Cadence')
assert len(t)==30 and all(float(v['IPS_delai'])<float(v['IPS_cadence'])<=5 for v in t)
assert all((int(v['Depassements'])==0)==(float(v['IPS_cadence'])==5) for v in t)
im=lire('../241-images/Images')
assert len(im)==7680 and len({v['Objet'] for v in im})==24
for v in im:
 assert abs(float(v['TX_ms'])-int(v['Octets'])*.008/int(v['Mbps']))<1e-8
 assert (float(v['Reste_ms'])>=0)==bool(v['Surface_C'])
 if v['Surface_C']:assert (float(v['Surface_C'])<=float(v['Cible_C']))==bool(int(v['Thermique_OK']))
assert len(lire('../241-images/Courant'))==96
q=lire('../242-charge/Selection')
assert len(q)==24 and {(v['Fab'],v['Mode'],v['Consigne_mA']) for v in q if v['Motif']=='Essai'}=={(f,'Charge_seule',n) for f in ('J','P') for n in ('175','200')}
assert len(lire('../242-charge/Courants'))==216 and len(lire('../242-charge/Tensions'))==2160
for v in lire('../242-charge/Suspension'):
 if float(v['Plafond_AXP_A'])==.5:assert float(v['Marge500_A'])<0
q=lire('../243-plafonds/Synthese')
assert len(q)==16 and all(int(v['Paires_net'])==(473 if v['Carte'] in ('H237-B','H237-D') else 471) and int(v['Dessins'])==362 and int(v['Proches_seuil'])==0 for v in q)
assert len(lire('../243-plafonds/Ecarts'))==8
p=lire('../243-plafonds/Mesures')
assert len(p)==sum(int(x['Paires_net']) for x in q) and sum(int(v['Signale']) for v in p)==3184
t=lire('../243-plafonds/Traits')
assert len(t)==sum(v['Nature']=='Texte' for v in p) and max(float(v['Ecart_poly_mm']) for v in t)<.0002
assert {(v['Ref'],v['Pad']) for v in t if v['KiCad_mm'] and float(v['Ecart_trait_mm'])>.0003}=={('C93','U95.7'),('U3','U3.5'),('U151','U152.6')}
assert len(lire('../244-contours/Affectations'))==79
assert len(lire('../244-contours/Restes'))==176
z=lire('../244-contours/Zones')
assert len(z)==2 and all(float(v['Difference_mm2'])==0 for v in z)
q=lire('../244-contours/test-reports/Contours/Profils')
assert [int(r['Violations']) for r in q]==[96,943,709]
assert all(r['Parite']==r['Ouverts']=='0' for r in q)
print('Contrôles H230 à H244 terminés')
