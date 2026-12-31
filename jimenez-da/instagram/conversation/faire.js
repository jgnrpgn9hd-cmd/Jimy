// node faire.js : fabrique les 5 images du carrousel « On passe ? ». Polices : FNT=<dossier fontsource>
const {chromium}=require('playwright'),fs=require('fs'),F=process.env.FNT,R=__dirname+'/../../',b=(p,t)=>`data:${t};base64,`+fs.readFileSync(p).toString('base64');
const cap=b(F+'/caprasimo/package/files/caprasimo-latin-400-normal.woff2','font/woff2'),al=w=>b(F+`/alegreya/package/files/alegreya-latin-${w}-normal.woff2`,'font/woff2');
const img=n=>b(R+'essai-tableaux/img/'+n,'image/jpeg'),logo=c=>`<img class="lo" src="${b(R+'logo/los-jimenez/logo-'+c+'.svg','image/svg+xml')}">`;
const logoB=`<img class="lo" src="data:image/svg+xml;base64,${Buffer.from(fs.readFileSync(R+'logo/los-jimenez/logo-creme.svg','utf8').replace('#8F2B1B','#2A1812')).toString('base64')}">`;
const ol=(s,c,o,r=-24)=>`<svg width="${s}" height="${s*.8}" viewBox="-27 -21.6 54 43.2" style="transform:rotate(${r}deg)"><ellipse rx="25" ry="19" fill="${c}"/><circle cx="14" r="7.5" fill="${o}"/></svg>`;
const S=[
`<main class="m">${logo('creme')}<div class="jr">vendredi</div><div class="h">19:02</div><div class="no"><b>Les voisins</b><i>maintenant</i><p>On passe dans dix minutes !</p></div><h2 class="b">Et vous n’avez<br>rien prévu.</h2></main>`,
`<main class="c">${logo('rouge')}<h2 style="top:210px">Ils attendent<br>votre réponse.</h2><div class="bu pt">${ol(104,'#2A1812','#2A1812')}${ol(104,'#2A1812a0','#0000')}${ol(104,'#2A181250','#0000')}</div></main>`,
`<main class="ph" style="background-image:linear-gradient(#2A181200 52%,#2A1812cc),url(${img('tranches.jpg')})"><div class="bu moi" style="bottom:96px">Venez.<br>Le jambon est tranché.</div></main>`,
`<main class="ph" style="background-image:linear-gradient(#0000 45%,#1a0d09d9),url(${img('pend.jpg')})"><div class="bu eux" style="bottom:206px">On apporte quoi ?</div><div class="bu moi" style="bottom:52px">Du pain. Le reste est là.</div></main>`,
`<main class="m r">${logoB}<h1>Dites ou<span>ı<u>${ol(64,'#2A1812','#F2E6CF')}</u></span>.<br>L’Espagne<br>est déjà là.</h1><p class="pi">Jambon, charcuterie et huile d’olive<br>d’Andalousie. losjimenez.com</p></main>`];
const css=`@font-face{font-family:C;src:url(${cap})}@font-face{font-family:A;font-weight:400;src:url(${al(400)})}@font-face{font-family:A;font-weight:700;src:url(${al(700)})}
*{margin:0;box-sizing:border-box}main{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:A;font-size:44px;line-height:1.25}
.m{background:#2A1812;color:#F2E6CF}.r{background:#8F2B1B}.c{background:#F2E6CF;color:#2A1812}.ph{background-size:cover;background-position:center}
.lo{position:absolute;left:84px;top:84px;width:230px}h1,h2{font:400 104px/1.08 C;position:absolute;left:84px;letter-spacing:-.01em}.b{bottom:96px;font-size:92px}
.jr{position:absolute;top:262px;width:100%;text-align:center;font-size:42px}.h{position:absolute;top:290px;width:100%;text-align:center;font:400 250px/1.15 C}
.no{position:absolute;left:84px;right:84px;top:640px;background:#F2E6CF;color:#2A1812;border-radius:34px;padding:30px 38px 34px}.no i{float:right;font-style:normal;font-size:34px;opacity:.65}.no p{font-size:50px}
.bu{position:absolute;border-radius:44px;padding:32px 46px;font-size:62px;line-height:1.15}.eux{left:84px;background:#fff;color:#2A1812;border-bottom-left-radius:8px}.moi{right:84px;background:#F2E6CF;color:#2A1812;border-bottom-right-radius:8px}
.pt{left:84px;bottom:300px;background:#fff;border-bottom-left-radius:10px;border-radius:120px 120px 120px 14px;padding:88px 100px;display:flex;gap:62px}
h1{top:420px;font-size:138px}h1 span{position:relative}u{position:absolute;left:50%;top:8px;margin-left:-28px;line-height:0;text-decoration:none}.pi{position:absolute;left:84px;bottom:96px}`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1350}});for(let i=0;i<S.length;i++){await p.setContent(`<style>${css}</style>`+S[i]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${__dirname}/${i+1}.png`})}await br.close()})()
