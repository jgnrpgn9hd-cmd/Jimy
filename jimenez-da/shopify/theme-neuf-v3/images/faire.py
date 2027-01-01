import cv2,numpy as np
from scipy import ndimage as nd
from PIL import Image
# jambon : pendu par la patte
def ham(f,a,o):
    i=Image.open(f).convert('RGBA').rotate(a,Image.BICUBIC,expand=True);i=i.crop(i.getchannel('A').point(lambda v:255*(v>20)).getbbox());i.save(o);print(o,i.size)
ham('site-jambon-entier.webp',46,'h1.png');ham('v-jambon-jabugo.png',-32,'h2.png')
# branche
b=cv2.imread('site-olivier.jpg').astype(np.float32);B,G,R=b[...,0],b[...,1],b[...,2]
d=B-np.maximum(G,R)            # bleu du ciel
bg=cv2.GaussianBlur(np.where(d>35,d,0),(0,0),60)/np.maximum(cv2.GaussianBlur((d>35).astype(np.float32),(0,0),60),1e-3)
a=np.clip(1.15-d/np.maximum(bg,30)*1.35,0,1);a=np.clip((a-.12)/.7,0,1)
h,w=a.shape;a[int(h*.833):]=0;a[int(h*.66):,:int(w*.072)]=0
l,n=nd.label(a>.35);s=nd.sum(a>.35,l,range(1,n+1));keep=np.isin(l,[k+1 for k in range(n) if s[k]>2500]);keep=nd.binary_dilation(keep,iterations=4);a*=keep
o=b.copy();lim=np.maximum(G,R)*1.0;o[...,0]=np.minimum(B,np.minimum(lim,G*.80))
a=cv2.erode(a,np.ones((3,3)));a=cv2.GaussianBlur(a,(0,0),.8)
im=np.dstack([o,a*255]).astype(np.uint8);im=cv2.rotate(im,cv2.ROTATE_90_CLOCKWISE);ys,xs=np.where(im[...,3]>30);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('o1.png',im);print('branche',im.shape)

# feuille coupee par le bord : bout arrondi
H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W]
cx=int(np.median(np.where(im[H-3,:,3]>128)[0]));ww=(im[H-3,:,3]>128).sum();L=170
e=np.clip((yy-(H-L))/L,0,1);lar=(ww/2+14)*np.sqrt(np.clip(1-e**2,0,1));m=(yy>H-L)&(abs(xx-cx)<ww/2+60)
im[...,3]=np.where(m,im[...,3]*np.clip(lar-abs(xx-cx)+.5,0,1),im[...,3]).astype(np.uint8)
def ef(pts):
    z=np.zeros(im.shape[:2],np.uint8);f=2160/1300;cv2.fillPoly(z,[np.array([[(x-752)*f,(y-8)*f] for x,y in pts],np.int32)],255);z=cv2.GaussianBlur(z,(0,0),2)
    im[...,3]=(im[...,3]*(1-z/255.)).astype(np.uint8)
ef([(740,90),(905,90),(880,118),(862,135),(856,160),(830,160),(805,180),(790,205),(782,212),(740,212)]);ef([(1020,50),(1068,50),(1072,76),(1050,96),(1020,96)]);ef([(1100,1130),(1130,1130),(1150,1200),(1178,1262),(1178,1300),(1100,1300)])
z=np.zeros(im.shape[:2],np.uint8);f=2160/1361;cv2.fillPoly(z,[np.array([[(x-358)*f,y*f] for x,y in [(690,1168),(746,1168),(757,1205),(770,1245),(786,1288),(803,1324),(820,1350),(838,1366),(690,1366)]],np.int32)],255);z=cv2.GaussianBlur(z,(0,0),2);im[...,3]=(im[...,3]*(1-z/255.)).astype(np.uint8)
cv2.imwrite('o1.png',im)
# saucisson seul
s=np.array(Image.open('saucissons-sans-fond.webp').convert('RGBA'))[:,400:820];k=1100/1403
rgb=s[...,:3][...,::-1].copy();al=s[...,3]
P=lambda l:np.array([[int((x-1632)/k),int((y-8)/k)] for x,y in l],np.int32)
ext=P([(1676,240),(1690,200),(1735,170),(1715,160),(1735,120),(1752,118),(1755,8),(1788,8),(1786,120),(1792,160),(1785,178),(1815,192),(1836,240),(1852,330),(1868,450),(1882,620),(1880,760),(1862,805),(1850,815),(1850,860),(1815,890),(1850,1000),(1890,1060),(1865,1080),(1840,1040),(1800,960),(1785,900),(1762,870),(1762,836),(1715,812),(1690,770),(1683,640),(1682,480),(1670,320)])
inn=P([(1690,260),(1735,195),(1800,205),(1835,330),(1852,480),(1862,640),(1862,740),(1840,785),(1770,815),(1712,785),(1700,640),(1700,480)])
M=np.full(al.shape,cv2.GC_BGD,np.uint8);cv2.fillPoly(M,[ext],cv2.GC_PR_FGD);cv2.fillPoly(M,[inn],cv2.GC_FGD);M[al<60]=cv2.GC_BGD
cv2.grabCut(rgb,M,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
g=((M==1)|(M==3)).astype(np.uint8)
# ficelle du bas : claire sur fond rouge
yy=np.arange(al.shape[0])[:,None]*np.ones((1,al.shape[1]));e=np.zeros_like(g);cv2.fillPoly(e,[ext],1)
lum=rgb.astype(float);cl=(lum[...,1]>105)&(e>0)&(al>60);bas=yy>(842-8)/k;g=np.where(bas,cl,g).astype(np.uint8)
ht=yy<(175-8)/k;g=np.where(ht,(e>0)&(al>90),g).astype(np.uint8)
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5)));l,n=nd.label(g);z=nd.sum(g,l,range(1,n+1));g=np.isin(l,[i+1 for i in range(n) if z[i]>150]).astype(np.float32)
from scipy.interpolate import splprep,splev
bd=np.array([(1697,203),(1680,238),(1676,300),(1682,400),(1689,480),(1691,600),(1689,700),(1693,760),(1707,798),(1740,822),(1768,830),(1805,818),(1840,806),(1864,780),(1876,720),(1876,620),(1871,520),(1865,440),(1855,350),(1842,270),(1824,212),(1798,188),(1755,183),(1720,187)],float)
tk,_=splprep([np.r_[bd[:,0],bd[0,0]],np.r_[bd[:,1],bd[0,1]]],s=6,per=True);xy=np.array(splev(np.linspace(0,1,600),tk)).T
body=np.zeros_like(al);cv2.fillPoly(body,[np.array([[(x-1632)/k*8,(y-8)/k*8] for x,y in xy],np.int32)],255,cv2.LINE_AA,3)
dans=(yy>(196-8)/k)&(yy<(806-8)/k)
body=np.minimum(body,np.where(yy<(430-8)/k,al,255))
g=np.where(dans,body/255.,np.maximum(g,body/255.)).astype(np.float32)
A=cv2.GaussianBlur(g,(0,0),1.1);A=np.clip((A-.3)/.6,0,1)
q=np.dstack([rgb,(A*255)]).astype(np.uint8);ys,xs=np.where(q[...,3]>30);q=q[:ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('s1.png',q);print('saucisson',q.shape)

D='/home/user/Jimy/jimenez-da/shopify/theme-neuf-v3/images/'
import os;os.makedirs(D,exist_ok=True)
for h,a in [('jabugo',-32),('b100',46),('b50',46),('campo',52),('cebo',-48)]:
    i=Image.open('v-jambon-%s.png'%h).convert('RGBA').rotate(a,Image.BICUBIC,expand=True);i=i.crop(i.getchannel('A').point(lambda v:255*(v>20)).getbbox());i.save(D+'pend-jambon-%s.webp'%h,quality=90,method=6);print(h,i.size)
i=Image.open('s1.png');i.save(D+'pend-saucisson.webp',quality=90,method=6)
i=Image.open('o1.png');i=i.resize((1250,round(1250*i.height/i.width)),Image.LANCZOS);i.save(D+'pend-olivier.webp',quality=88,method=6);print(i.size)
