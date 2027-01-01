from pathlib import Path
import tempfile,subprocess
tests="""<script>
function verify(test){if(!test)throw Error('Échec du plan')}
verify(menu.options.length===166)
el('tp').click()
verify(menu.options.length===30 && [...menu.options].every(o=>/^TP[0-9]+$/.test(o.value)))
el('all').click()
for (const r of Object.keys(data)){
 menu.value=r;show()
 verify(el('name').textContent.startsWith(r+' ·') && el('f'+data[r].side).style.display!=='none')
 verify(Math.abs(parseFloat(el('part').getAttribute('cx'))-(data[r].side?204.5-data[r].x:data[r].x))<.001)
}
query.value='VLOGIC';filter();verify([...menu.options].some(o=>o.value==='C28'))
query.value='inexistant';filter();verify(el('name').textContent==='Aucun résultat')
document.body.dataset.verification='ok'
</script>"""
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'test.html';p.write_text(Path('Plan.html').read_text().replace('</html>',tests+'</html>'))
 page=subprocess.check_output(['google-chrome','--headless','--disable-background-networking','--disable-gpu','--no-first-run','--user-data-dir='+d+'/profil','--dump-dom',p.as_uri()])
 assert b'<body data-verification="ok">' in page
print('Chrome · 166 repères, 30 TP, faces, abscisses, filtre VLOGIC et recherche vide vérifiés.')
