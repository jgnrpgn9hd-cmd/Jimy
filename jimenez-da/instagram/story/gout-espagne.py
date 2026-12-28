# enleve l'accent en trop sur le q d'« iberique » et remet le vrai logo
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]);g=cv2.imread(sys.argv[2],-1).astype(float)
a[1049:1060,246:264]=a[1036:1047,246:264]  # fond uni pris juste au-dessus
b=a[280:340,40:385];r=np.linspace(0,1,345)[None,:,None];n=a[270:330,20:38].reshape(-1,3).mean(0);d=a[280:340,390:410].reshape(-1,3).mean(0)
rg=np.random.default_rng(1);a[280:340,40:385]=(n*(1-r)+d*r+rg.normal(0,1.2,(60,345,1))).clip(0,255)
h,w=g.shape[:2];y,x=334-h,49;al=g[...,3:]/255;a[y:y+h,x:x+w]=a[y:y+h,x:x+w]*(1-al)+g[...,:3]*al
cv2.imwrite('gout-espagne.png',a)
