"""Tester uniquement les substitutions sans déplacer ni router P1E."""
import re,csv,subprocess,shutil,tempfile
from pathlib import Path
src=Path('../../Cyclope-P1E/Dossier')
def change(s,ref,original,replacement,number):
    rx=r'(\(property "Reference" "'+ref+r'"(?:(?!\(property "Reference").)*?\(property "Value" ")'+re.escape(original)+'"'
    s,count=re.subn(rx,lambda m:m.group(1)+replacement+'"',s,flags=re.S)
    assert count==number,(ref,count)
    return s
def trial(variant):
    name=['temoin','pg','pont','reset220','reset100','economique'][variant]
    with tempfile.TemporaryDirectory() as temp:
        dest=Path(temp)/name
        shutil.copytree(src,dest)
        for file in ('P1A.kicad_sym','F04.kicad_sch','P1A.kicad_pcb'):
            path=dest/file
            text=path.read_text()
            for r,old,a,b in [('R9','511k 1%','56k 1%','5k6 1%'),('R10','91k 0.1%','10k 0.1%','1k 0.1%'),('R11','100k','4k7','4k7')]:
                value=old if not variant else (b if variant>=2 else a)
                text=change(text,r,old,value,2 if file.startswith('F04') else 1)
            path.write_text(text)
        if variant>=3:
            for file in ('P1A.kicad_sym','F06.kicad_sch','P1A.kicad_pcb'):
                path=dest/file
                text=change(path.read_text(),'C12','1u','100n' if variant==4 else '220n',2 if file.startswith('F06') else 1)
                path.write_text(text)
        if variant==5:
            for file in ('P1A.kicad_sym','F04.kicad_sch','P1A.kicad_pcb'):
                path=dest/file
                path.write_text(change(path.read_text(),'R10','1k 0.1%','1k 1%',2 if file.startswith('F04') else 1))
        if not variant:assert (src/'P1A.kicad_pcb').read_bytes()==(dest/'P1A.kicad_pcb').read_bytes()
        def run(*cmd):
            return subprocess.run(['kicad-cli',*cmd],cwd=dest,capture_output=True,text=True)
        for tool,act,ext in [('sch','erc','sch'),('pcb','drc','pcb')]:
            report=f'{name}-{act}.rpt'
            opts=['--schematic-parity','--all-track-errors'] if act=='drc' else []
            proc=run(tool,act,*opts,'--exit-code-violations','-o',report,'P1A.kicad_'+ext)
            content=(dest/report).read_text().replace(str(dest)+'/','')
            Path(report).write_text(content)
            if act=='erc':
                assert proc.returncode==5 and content.count('[pin_not_connected]')==10
            else:
                assert proc.returncode==0 and 'Found 0 DRC violations' in content
            print(name,act,proc.returncode)
        check=run('sch','export','netlist','--format','kicadxml','-o','x.xml','P1A.kicad_sch')
        assert check.returncode==0
        import xml.etree.ElementTree as ET
        tree=ET.parse(dest/'x.xml')
        nets={(i.get('ref'),i.get('pin')):n.get('name').split('/')[-1] for n in tree.findall('.//net') for i in n.findall('node')}
        refs=['R9','R10','R11','C12']
        for ref in refs:
            row=tree.find('.//comp[@ref="'+ref+'"]')
            assert '_0402_' in row.findtext('footprint')
            yield [name,ref,row.findtext('value'),nets[ref,'1'],nets[ref,'2']]
with open('kicad.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['variante','repère','valeur','1','2'])
    for n in range(6):w.writerows(trial(n))
