import sys,numpy as np,base64
from PIL import Image,ImageFilter,ImageDraw
im=Image.open(sys.argv[1]).convert('RGB'); W=930; H=round(im.height*W/im.width)
im=im.resize((W,H),Image.LANCZOS); im=im.crop((3,0,W-14,H-6)); w,h=im.size   # retire le petit trait blanc du bord
d=ImageDraw.Draw(im); 
a=np.asarray(im).astype(float).copy()
# petit defaut blanc a droite
x0=int(1040/1088*W)-3
if x0<w: a[90:200,x0:]=a[90:200,x0-6:x0-5]
L=(1080-w)//2
haut=np.median(np.concatenate([a[:300,:20],a[:300,-20:]],1).reshape(-1,3),0)
o=np.ones((1350,1080,3))*haut; o[:h,L:L+w]=a
yy,xx=np.mgrid[:1350,:1080]
f=np.minimum((xx-L)/95,(L+w-1-xx)/45).clip(0,1); f=f*f*(3-2*f)
g=((h-1-yy)/16).clip(0,1); f=f*g*(yy<h)
o=o*f[...,None]+haut*(1-f[...,None])
Image.fromarray(o.clip(0,255).astype('uint8')).save(sys.argv[2])
