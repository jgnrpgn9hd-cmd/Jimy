// Assemble l'essai en une seule page : node build.js [2] -> essai.html
const V=process.argv[2]=='2';
const fs=require('fs'),T=__dirname+'/../shopify/theme-range/assets/';
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
let h=fs.readFileSync(__dirname+(V?'/page-2.html':'/page.html'),'utf8');
h=h.replace('/*POLICES*/',()=>fs.readFileSync(T+'polices.css','utf8'));
h=h.replace(/\{\{(logo[^}]*)\}\}/g,(_,f)=>b(T+f+'.svg','image/svg+xml'));
if(V){ // chaque photo n'est stockee qu'une fois
 const I={};const n=f=>{I[f]=1;return f};
 h=h.replace(/srcset="\{\{([^}]+)\}\}"/g,(_,f)=>`data-is="${n(f)}"`).replace(/src="\{\{([^}]+)\}\}"/g,(_,f)=>`data-i="${n(f)}"`).replace(/'\{\{([^}]+)\}\}'/g,(_,f)=>`IMG['${n(f)}']`);
 for(const f in I)I[f]=b(__dirname+'/img/'+f,f.endsWith('webp')?'image/webp':'image/jpeg');
 h=h.replace('<script>const PRODUITS=',()=>`<script>const IMG=${JSON.stringify(I)};document.querySelectorAll('[data-is]').forEach(e=>e.srcset=IMG[e.dataset.is]);document.querySelectorAll('[data-i]').forEach(e=>e.src=IMG[e.dataset.i]);</script>\n<script>const PRODUITS=`);
}
h=h.replace(/\{\{([^}]+)\}\}/g,(_,f)=>b(__dirname+'/img/'+f,f.endsWith('webp')?'image/webp':'image/jpeg'));
const P=JSON.parse(fs.readFileSync(__dirname+'/produits.json'));for(const k in P)P[k].i=k.startsWith('epaule')?'':b(__dirname+`/img/p/${k}.webp`,'image/webp');
const ep=b(__dirname+'/img/p/epaule-cebo.webp','image/webp');
h=h.replace('/*PRODUITS*/',()=>JSON.stringify(P)).replace('const P=PRODUITS,',()=>`const EP="${ep}";for(const k in PRODUITS)PRODUITS[k].i||(PRODUITS[k].i=EP);const P=PRODUITS,`);
fs.writeFileSync(__dirname+(V?'/los-jimenez-essai-2.html':'/los-jimenez-essai.html'),h);console.log(Math.round(h.length/1024)+' Ko');
