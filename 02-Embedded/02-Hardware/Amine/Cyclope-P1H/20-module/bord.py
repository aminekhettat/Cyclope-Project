"""Étude paramétrique sur copies sans toucher au cuivre ni aux règles de P1E."""
import tempfile,shutil,subprocess,json,csv,hashlib
from pathlib import Path
import pcbnew as k
src=Path('../../Cyclope-P1E/Dossier')
def drc(dest):
    subprocess.run(['kicad-cli','pcb','drc','--severity-error','--schematic-parity','--format','json','-o','drc.json','P1A.kicad_pcb'],cwd=dest,check=True,stdout=subprocess.DEVNULL)
    return json.loads((dest/'drc.json').read_text())
origin=k.LoadBoard(str(src/'P1A.kicad_pcb'))
assert origin.GetCopperLayerCount()==4
u=origin.FindFootprintByReference('U4')
ids={str(p.m_Uuid.AsString()):int(p.GetNumber()) for p in u.Pads() if p.GetNumber() and 15<=int(p.GetNumber())<=26}
assert len(ids)==12
def trial(d):
    with tempfile.TemporaryDirectory() as temp:
        dest=Path(temp)/'copie'
        shutil.copytree(src,dest)
        path=dest/'P1A.kicad_pcb'
        text=path.read_text()
        assert text.count(' 83.5)')==8
        path.write_text(text.replace(' 83.5)',f' {82+d:g})'))
        pcb=k.LoadBoard(str(path))
        pcb.BuildConnectivity()
        k.ZONE_FILLER(pcb).Fill(pcb.Zones())
        k.SaveBoard(str(path),pcb)
        assert pcb.GetCopperLayerCount()==4
        proj=dest/'P1A.kicad_pro'
        settings=json.loads(proj.read_text())
        rules=settings['board']['design_settings']['rules']
        assert rules['min_copper_edge_clearance']==.5
        hard=drc(dest)
        pins=[]
        for v in hard['violations']:
            match=[ids[i['uuid']] for i in v['items'] if i['uuid'] in ids]
            if v['type']=='copper_edge_clearance' and match:pins+=match
        gap=round(d-.95,3)
        rules['min_copper_edge_clearance']=gap
        proj.write_text(json.dumps(settings))
        opt=drc(dest)
        return [d,gap,round(1.5-d,3),len(hard['violations']),len(hard['violations'])-len(pins),len(opt['violations']),len(opt['unconnected_items']),len(opt['schematic_parity']),' '.join(map(str,sorted(pins)))]
with open('bord.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('extension_mm règle_étude_mm jeu_fond_mm erreurs_050 autres_050 erreurs_étude non_connectés parité U4_en_écart_050'.split())
    for d in [1.15,1.2,1.25,1.3,1.35,1.4,1.45]:
        row=trial(d)
        w.writerow(row)
        f.flush()
