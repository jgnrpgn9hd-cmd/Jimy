// Assemble l'essai en une seule page : node build.js -> essai.html
const fs=require('fs'),T=__dirname+'/../shopify/theme-range/assets/';
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
let h=fs.readFileSync(__dirname+'/page.html','utf8');
h=h.replace('/*POLICES*/',()=>fs.readFileSync(T+'polices.css','utf8'));
h=h.replace(/\{\{(logo[^}]*)\}\}/g,(_,f)=>b(T+f+'.svg','image/svg+xml'));
h=h.replace(/\{\{([^}]+)\}\}/g,(_,f)=>b(__dirname+'/img/'+f,f.endsWith('webp')?'image/webp':'image/jpeg'));
const P=JSON.parse(fs.readFileSync(__dirname+'/produits.json'));for(const k in P)P[k].i=k.startsWith('epaule')?'':b(__dirname+`/img/p/${k}.webp`,'image/webp');
const ep=b(__dirname+'/img/p/epaule-cebo.webp','image/webp');
h=h.replace('/*PRODUITS*/',()=>JSON.stringify(P)).replace('const P=PRODUITS,',()=>`const EP="${ep}";for(const k in PRODUITS)PRODUITS[k].i||(PRODUITS[k].i=EP);const P=PRODUITS,`);
fs.writeFileSync(__dirname+'/los-jimenez-essai.html',h);console.log(Math.round(h.length/1024)+' Ko');
