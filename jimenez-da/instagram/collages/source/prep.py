import cv2,numpy as np,glob
U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/'
a=cv2.imread(glob.glob(U+'15127d64*')[0]);k=1.0774*1373/900
p=np.float32([(83,690),(90,740),(130,805),(200,842),(300,835),(400,790),(470,720),(505,650),(150,560),(285,514),(400,535),(470,585),(105,620)])*k+[600,0]
(c,(d1,d2),an)=cv2.fitEllipse(p.astype(np.float32));print(c,d1,d2,an)
S=860;t=np.deg2rad(an);u=np.array([np.cos(t),np.sin(t)])*d1/2*.965;v=np.array([-np.sin(t),np.cos(t)])*d2/2*.965
c=np.array(c);src=np.float32([c,c+u,c+v])
e1=np.array([np.cos(t),np.sin(t)])*S/2;e2=np.array([-np.sin(t),np.cos(t)])*S/2;o=np.array([S/2,S/2]);dst=np.float32([o,o+e1,o+e2])
r=cv2.warpAffine(a,cv2.getAffineTransform(src,dst),(S,S),flags=cv2.INTER_LANCZOS4)
f=r.astype(np.float32)/255;f=np.clip(f,0,1)**.74;hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);hsv[...,1]*=1.05;f=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
# lumiere plus egale
L=cv2.GaussianBlur(f.mean(2),(0,0),150);f*=((L.mean()/L)**.75)[...,None]
Y,X=np.mgrid[:S,:S];m=np.clip(S/2-1-np.hypot(X-S/2,Y-S/2),0,1)
cv2.imwrite('tranche.png',np.dstack([np.clip(f,0,1)*255,m*255]).astype(np.uint8))
h=cv2.imread(glob.glob(U+'946a2fbc*')[0]).astype(np.float32)/255
hs=cv2.cvtColor(h,cv2.COLOR_BGR2HSV);V=h.max(2);sat=hs[...,1];w=np.clip((V-.35)/.4,0,1)*np.clip((.55-sat)/.35,0,1);w=cv2.GaussianBlur(w,(0,0),2)[...,None]
w2=np.clip((V-.42)/.3,0,1)*np.clip((.62-sat)/.3,0,1);red=np.clip((sat-.55)/.2,0,1)*np.clip((h[...,2]-.3)/.2,0,1)+1e-3
base=np.dstack([cv2.GaussianBlur(h[...,c]*red,(0,0),60)/cv2.GaussianBlur(red,(0,0),60) for c in range(3)])
lum=h.mean(2,keepdims=True);w3=cv2.GaussianBlur(w2,(0,0),1.5)[...,None]
fat=lum*np.float32([.70,.80,1.0])*.76+base*(.35+.75*lum)*.36
h=h*(1-w3*.86)+fat*w3*.86
hs=cv2.cvtColor(np.clip(h,0,1).astype(np.float32),cv2.COLOR_BGR2HSV);H=hs[...,0];vio=(H>200)&(H<345);H[vio]=350;hs[...,1]=np.clip(hs[...,1]*1.05,0,1);hs[...,2]=np.clip(hs[...,2],0,1)**.82
h=np.clip(cv2.cvtColor(hs,cv2.COLOR_HSV2BGR),0,1)
h=h[60:2500,40:1690];cv2.imwrite('jambon.jpg',(h*255).astype(np.uint8),[1,93]);print(h.shape)
b=cv2.imread('../oli/i039',cv2.IMREAD_COLOR);g=b.min(2);msk=(g>232).astype(np.uint8);ff=msk.copy();n,lab=cv2.connectedComponents(msk);bg=lab==lab[3,3];al=(~bg).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(al);i=1+st[1:,4].argmax();al=(lab==i).astype(np.uint8)*255;x,y,ww,hh,_=st[i];print(x,y,ww,hh)
al=cv2.erode(al,np.ones((5,5)));al=cv2.GaussianBlur(al,(0,0),1.2);cv2.imwrite('bouteille.png',np.dstack([b,al])[y-4:y+hh+4,x-4:x+ww+4])
