// Assemble la maquette en une page : node build.js
const fs=require('fs'),D=__dirname+'/',T=D+'../shopify/theme-range/assets/',b=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64'),r=f=>fs.readFileSync(D+f,'utf8');
const I={l:b(T+'logo-clair.svg','image/svg+xml'),n:b(T+'logo.svg','image/svg+xml')};for(const f of fs.readdirSync(D+'img'))I[f]=b(D+'img/'+f,'image/jpeg');
let h=r('page.html');for(const[k,v]of[['/*POLICES*/',fs.readFileSync(T+'polices.css','utf8')],['/*CSS*/',r('tunnel.css')],['/*IMG*/',JSON.stringify(I)],['/*DATA*/',JSON.stringify(JSON.parse(r('produits.json')))],['/*JS*/',r('tunnel.js')]])h=h.replace(k,()=>v);
fs.writeFileSync(D+'los-jimenez-tunnel.html',h);console.log(Math.round(h.length/1024)+' Ko');
