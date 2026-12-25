# Prepare chaque photo a sa taille finale exacte, sans jamais l'agrandir
from PIL import Image,ImageFilter
import json,sys
S='/tmp/claude-0/s/235209592962/scratchpad/'
C,N,R='#F2E6CF','#2A1812','#8F2B1B'
# nom: (source, (x,y,l,h) ou None, largeur finale, fond, plein cadre)
L={
'01-saucissons':('vid/sau/big.jpg',(0,120,1968,2460),1440,N,1),
'02-olives':('ph/entree-olives.jpg',(0,150,1071,1190),1040,C,0),
'03-jambon':('ph/v-jambon-b100.png',None,960,R,0),
'04-huile':('ph/entree-huile.jpg',(430,0,1420,1594),1120,N,0),
'05-saucisson':('pub/sal.jpg',None,1080,C,0),
'06-glands':('ph/glands.jpg',(0,120,736,860),730,N,0),
'07-tranches':('pub/src/v-lomito-bellota.jpg',None,1080,R,0),
'08-ceramique':('ph/ceramique.jpg',(0,380,1080,1200),1060,C,0),
'09-chorizo':('vid/t/chorizo.jpg',(620,0,1530,1717),1120,N,0),
'10-morcon':('pub/src/v-morcon-chorizo.png',None,980,C,0),
}
o={}
for k,(f,c,W,bg,full) in L.items():
    m=Image.open(S+f);m=m.convert('RGBA' if f.endswith('png') else 'RGB')
    if c: m=m.crop((c[0],c[1],c[0]+c[2],c[1]+c[3]))
    H=round(W*m.height/m.width); z=W/m.width; assert z<=1,(k,z)
    m=m.resize((W,H),Image.LANCZOS)
    if m.mode=='RGB': m=m.filter(ImageFilter.UnsharpMask(.8,55,2))
    m.save(S+f'pub/net/p/{k}.png'); o[k]=dict(W=W,H=H,bg=bg,full=full); print(k,W,H,round(z,2))
json.dump(o,open(S+'pub/net/p/l.json','w'))
