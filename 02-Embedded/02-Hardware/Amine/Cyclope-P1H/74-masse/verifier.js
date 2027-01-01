const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const page=fs.readFileSync('comparatif.html','utf8');
const env={coque:{value:'X5.5'},alu:{value:'compacte'},pack:{valueAsNumber:27,checkValidity:()=>true},vue:{}};
const doc={getElementById:id=>env[id],addEventListener:()=>{}};
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0]+`
assert.equal(data.length,35);
for(const row of data){
 const o=calc(row.version,row.plaque,27);
 assert.equal(o.items.length,15);assert.equal(o.degrees.length,2);
 assert.ok(Math.abs(o.items.reduce((s,v)=>s+Number(v.max_modele_g),0)-o.max)<.0002);
 assert.ok(Math.abs(o.items.reduce((s,v)=>s+Number(v.nom_g),0)-row.nom_g)<.0002);
 assert.ok(Math.abs(o.margin-row.marge_max_g)<.0002);
 assert.ok(o.margin<0);
 assert.ok(Math.abs(calc(row.version,row.plaque,24).margin-o.margin-3)<1e-8);
}
assert.ok(by('vue').innerHTML.includes('55,15 g'));
by('pack').valueAsNumber=24;render();assert.ok(by('vue').innerHTML.includes('52,15 g'));
`,{document:doc,assert});
console.log('35 bilans, 525 postes et variation du pack contrôlés');
