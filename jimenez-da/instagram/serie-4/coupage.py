# prolonge le fond gris du studio vers le haut, sans agrandir la photo
import cv2,numpy as np,glob
S='/tmp/claude-0/s/235209592962/scratchpad/';a=cv2.imread(glob.glob(S+'matilla/img/*picual-07*')[0]);a=a[:,318:1398].astype(np.float32);h=a.shape[0]
a=a[0:h];top=cv2.GaussianBlur(a[:40],(0,0),40).mean(0);xs=np.linspace(-1,1,1080);top=np.stack([np.polyval(np.polyfit(xs,top[:,c],3),xs) for c in range(3)],1)
H=1350;o=np.zeros((H,1080,3),np.float32);d=H-h;o[d:]=a;o[:d]=top;g=np.linspace(0,1,70)[:,None,None];o[d:d+70]=top*(1-g)+a[:70]*g
o[:d+35]+=np.random.default_rng(1).normal(0,1.3,(d+35,1080,1));cv2.imwrite(S+'pub/coupage.png',o.clip(0,255).astype(np.uint8))
