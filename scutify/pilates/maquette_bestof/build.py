# Assemble la maquette best-of : python3 build.py
import re
M='../maquette_accueil/'
g=open(M+'gen.py').read()
LOGO=open(M+'logo_inline.svg').read()
FAV=re.search(r"^FAV = '([^']*)'",g,re.M).group(1)
A='../shopify/assets/'
P=[('cercle','Le cercle','38 cm, deux poignées',None,'vaure-photo-piece-cercle.webp','debut',''),
   ('bandes','Les 3 bandes','Légère, moyenne, forte',None,'vaure-photo-piece-bandes.webp','force',''),
   ('brique','La brique','22,8 × 15,2 × 7,2 cm, 180 g',None,'vaure-photo-piece-brique.webp','debut',''),
   ('ballon','Le petit ballon','25 cm, tube de gonflage inclus',None,'vaure-photo-piece-ballon.webp','debut force',''),
   ('planche','La planche 7 en 1','52 × 41 × 11,5 cm',119,'vaure-photo-piece-planche-rose.webp','planche force','vaure-photo-planche-salon.webp')]
grid=''
for h,n,d,p,i,f,i2 in P:
    b2=f'<img class="b2" src="{A}{i2}" alt="" loading="lazy">' if i2 else ''
    bd='<span class="bd">Nouveau</span>' if h=='planche' else ''
    if p:
        qa=f'<button class="qa add" type="button" data-n="{n}" data-p="{p}" data-i="{i}">Ajouter au panier</button>'
        pr=f'<span>{p}&nbsp;€</span><span class="sw"><i style="background:#E7B9C3"></i><i style="background:#8E7CC3"></i><i style="background:#1d1d1f"></i></span>'
    else:
        qa='<a class="qa" href="#">Me prévenir de sa sortie</a>'
        pr='<span style="color:var(--doux)">Prix à venir</span>'
    grid+=f'<div class="pc rv" data-f="{f}"><div class="im"><a href="#" class="ph">{bd}<img src="{A}{i}" alt="{n}" loading="lazy">{b2}</a>{qa}</div><h3>{n}</h3><div class="d">{d}</div><div class="pr">{pr}</div></div>\n'
mega=''.join(f'<a class="pr" href="#collection"><div class="ph"><img src="{A}{i}" alt="" loading="lazy"></div><b>{n}</b><span>{(str(p)+" €") if p else "Prix à venir"}</span></a>' for h,n,d,p,i,f,i2 in P)
K={'cercle':'anneau magic circle debuter','bandes':'elastique resistance debuter','brique':'bloc yoga debuter','ballon':'balle debuter','planche':'board reformer resistance corde'}
rech=''.join(f'<a class="ri" href="#collection" data-k="{K[h]} {f}"><div class="ph"><img src="{A}{i}" alt="" loading="lazy"></div><span><b>{n}</b><small>{d}</small><small>{(str(p)+"&nbsp;€") if p else "Prix à venir"}</small></span></a>' for h,n,d,p,i,f,i2 in P)
av=re.search(r"AVIS_EXEMPLE=\[(.*?)\n\]",g,re.S).group(1)
AV=eval('['+av+']')
avis=''.join(f'<article><span class="s" aria-label="{e} sur 5">{"★"*e}{"☆"*(5-e)}</span><h3>{t}</h3><p>{x}</p><span class="n">{n}<small>{v}</small></span></article>' for n,v,e,t,x in AV)
s=open('src.html').read()
for k,v in {'{{LOGO}}':LOGO,'{{FAV}}':FAV,'{{GRID}}':grid,'{{MEGA}}':mega,'{{RECH}}':rech,'{{AVIS}}':avis,'{{A}}':A}.items(): s=s.replace(k,v)
open('index.html','w').write(s)
print('ok',len(s))
