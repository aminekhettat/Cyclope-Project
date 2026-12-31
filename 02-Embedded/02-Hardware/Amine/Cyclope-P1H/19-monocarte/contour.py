"""Essais de contour sur copies jetables. Aucune piste déplacée."""
import tempfile,shutil,subprocess,json,csv
from pathlib import Path
import pcbnew as k

src=Path('../../Cyclope-P1E/Dossier')
assert json.loads((src/'P1A.kicad_pro').read_text())['board']['design_settings']['rules']['min_copper_edge_clearance']==.5
def run(path,*args):
    subprocess.run(['kicad-cli',*args],cwd=path,check=True,stdout=subprocess.DEVNULL)
def trial(d):
    with tempfile.TemporaryDirectory() as temp:
        dest=Path(temp)/'copie'
        shutil.copytree(src,dest)
        name='P1A.kicad_pcb'
        if d==1.5:
            run(dest,'sch','erc','--severity-error','-o','erc.rpt','P1A.kicad_sch')
            shutil.copyfile(dest/'erc.rpt','erc.rpt')
        else:
            path=dest/name
            text=path.read_text()
            if d==0:
                for uid in ('0af9f132-78f1-4e45-aaa4-b4ad581a4877','ae43edd5-d52d-4dc5-a4b2-047a34c62231'):
                    start=text.rindex('\n\t(gr_line',0,text.index(uid))
                    end=text.index('\n\t)',text.index(uid))+3
                    text=text[:start]+text[end:]
                text=text.replace('(xy 107 83.5) (xy 89 83.5) ','')
                assert text.count(' 83.5)')==2
            else:
                assert text.count(' 83.5)')==8
            path.write_text(text.replace(' 83.5)',f' {82+d:g})'))
            pcb=k.LoadBoard(str(path))
            pcb.BuildConnectivity()
            k.ZONE_FILLER(pcb).Fill(pcb.Zones())
            k.SaveBoard(str(dest/name),pcb)
        run(dest,'pcb','drc','--severity-error','--schematic-parity','--format','json','-o','drc.json',name)
        result=json.loads((dest/'drc.json').read_text())
        from collections import Counter
        errors=Counter(i['type'] for i in result['violations'])
        return [d,round(1.5-d,2),sum(errors.values()),errors['copper_edge_clearance'],len(result['unconnected_items']),len(result['schematic_parity']),str(dict(errors))]
with open('contour.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('extension_mm jeu_nominal_mm erreurs bord non_connectés parité détail'.split())
    for d in [1.5,0,1.15,1.25,1.30,1.4,1.45]:
        row=trial(d)
        w.writerow(row)
        print(row,flush=True)
