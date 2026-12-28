# python3 naturel.py <image> <sortie.png> : efface les textes, adoucit couleurs et reflets, ajoute un grain photo
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]);H,W=a.shape[:2]
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
m=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1,s in[(30,270,400,345,70),(50,430,690,772,70),(50,765,545,890,70),(50,880,500,995,70),(50,1040,505,1180,60),(505,1130,536,1172,110),(1000,485,1050,885,105)]:
    z=(g[y0:y1,x0:x1]>s).astype(np.uint8)*255;m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],z)
d=cv2.dilate(m,np.ones((13,13),np.uint8));fin=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
m=d.copy();m[:,990:]=fin[:,990:];m[1125:1180,500:]=fin[1125:1180,500:]  # traits fins sur la manche et la planche
a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)
# fond de gauche : surface lisse ajustee sur le fond reel
f=a.astype(np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u,v=xx/W*2-1,yy/H*2-1
zone=(f.max(2)<62)&(cv2.dilate(m,np.ones((25,25),np.uint8))==0)&(xx<520);B=np.stack([np.ones_like(u),u,v,u*u,v*v,u*v],-1)
fond=np.stack([(B@np.linalg.lstsq(B[zone],f[...,c][zone],rcond=None)[0]) for c in range(3)],-1)
t=np.zeros((H,W),np.float32);t[255:360,20:420]=1;t[415:770,30:695]=1;t[755:895,30:590]=1;t[880:1025,30:505]=1;t[1010:1230,30:470]=1;t[1035:1135,30:480]=1;lum=cv2.GaussianBlur(f.max(2),(0,0),5);t*=np.clip((75-lum)/18,0,1);t=cv2.GaussianBlur(t,(0,0),9)[...,None];f=f*(1-t)+fond*t
# reflets rabotes, moins de rouge, noirs releves, lumiere plus neutre
L=cv2.cvtColor((f.clip(0,255)/255).astype(np.float32),cv2.COLOR_BGR2LAB);l,A,Bb=cv2.split(L)
base=cv2.bilateralFilter(l,9,12,9);det=l-base;hi=np.clip((l-62)/30,0,1);l=base+det*(1-.38*hi);l=np.where(l>66,66+(l-66)*.62,l)
l=2.2+l*.965+3*np.sin(np.pi*np.clip(l/100,0,1))
C=np.hypot(A,Bb);k=np.where(C>24,(24+(C-24)*.74)/np.maximum(C,1e-3),1)*.97;A=A*k;Bb=Bb*k+.3
f=cv2.cvtColor(cv2.merge([l,A,Bb]).astype(np.float32),cv2.COLOR_LAB2BGR)*255
# lumiere de fenetre venue de la droite + grain argentique leger
f*=(1+.13*np.exp(-(((xx-900)/620)**2+((yy-1080)/760)**2))-.05)[...,None]
r=np.random.default_rng(4);n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.8);n=n/n.std()*2.4+r.normal(0,1,(H,W));f+=n[...,None]
cv2.imwrite(sys.argv[2],f.clip(0,255).astype(np.uint8))
