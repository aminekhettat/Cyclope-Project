from pathlib import Path
src=Path('../11-camera/schema.py').read_text()
src=src.replace("'/f3/'","'/f3-filtre/'").replace("P1G-11b","P1G-25")
src=src.replace("catalog={","catalog={'1k':('0402WGF1001TCE','C11702'),'4k7':('0402WGF4701TCE','C25900'),'10n':('CL05B103KA5NNNC','C318576'),")
for i,(pin,r) in enumerate([('CAM_REQ',1),('EIO',5),('EANA',6),('ECORE',7)]):
 src=src.replace(f"R{r} 100k {pin} GND",f"R{r} 4k7 {pin} GND','R{i+8} 1k CMD{i} {pin}','C{i+9} 10n {pin} GND")
src=src.replace("'V33 GND CAM_REQ EIO EANA ECORE' if io else 'V33 GND CAM_REQ EIO EANA NC'","'V33 GND CMD0 CMD1 CMD2 CMD3' if io else 'V33 GND CMD0 CMD1 CMD2 NC'",1)
src=src.replace('104.14+row*20.32','104.14+row*17.78')
src=src.replace(" text(20,231,"," text(20,222,'CMD0    •    demande caméra indépendante du verrou. CMD1    •    logique. CMD2    •    analogique. CMD3    •    cœur externe uniquement.')\n text(20,231,")
exec(src)
