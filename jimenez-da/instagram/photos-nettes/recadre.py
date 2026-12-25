# Recadrage 4:5 des photos libres de droits, jamais agrandies. Usage : recadre.py <sources> <sortie>
from PIL import Image
import sys
G,D=sys.argv[1:3]
L=[('1-jambon','4871265',.5,.5,1),('2-olivier','u1758818710855',.5,.5,1),('3-huile','4109912',.42,.5,1),('4-tapas','24706530',.5,.5,1),('5-olives','u1698775942613',.5,.5,1)]
for n,f,cx,cy,z in L:
    m=Image.open(f'{G}/{f}.jpg').convert('RGB');W,H=m.size;w=int(min(W,H*.8)*z);h=int(w*1.25)
    x=int((W-w)*cx);y=int((H-h)*cy);m=m.crop((x,y,x+w,y+h))
    if w>2160: m=m.resize((2160,2700),Image.LANCZOS)
    m.save(f'{D}/{n}.jpg',quality=94,subsampling=0);print(n,m.size)
