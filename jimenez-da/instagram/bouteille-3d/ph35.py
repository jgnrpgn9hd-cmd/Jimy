import numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
S=1350/736;W,H=1080,1350;X0=375-W/2/S
s=cv2.imread('/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/91620366-image.png')
M=np.zeros(s.shape[:2],np.uint8);cv2.fillPoly(M,[np.array([[353,248],[372,244],[393,248],[394,314],[411,328],[411,504],[393,517],[339,505],[334,498],[335,336],[352,316]])],255)
s=cv2.inpaint(s,M,4,cv2.INPAINT_TELEA)
b=cv2.warpAffine(s,np.float32([[S,0,-X0*S],[0,S,0]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).astype(np.float32);b+=.35*(b-cv2.GaussianBlur(b,(0,0),1.6))
CX,CY=(373.5-X0)*S,379.5*S;x,y=round(CX-350),round(CY-350);sl=np.s_[y:y+700,x:x+700]
r=cv2.imread('b3/r.png',-1).astype(np.float32)/65535;a=r[...,3:];p=np.concatenate([r[...,:3]*a,a],-1);p=cv2.resize(p,(700,700),interpolation=cv2.INTER_AREA);p=cv2.GaussianBlur(p,(0,0),.75)
sh=cv2.imread('b3/s.png',-1)[...,:3].astype(np.float32).mean(-1)/65535;sh=cv2.GaussianBlur(sh,(0,0),1.2);sh=np.clip(sh/np.percentile(sh,90),0,1)
B=b[sl]
# l'ombre ne fonce que ce qui est au soleil, sur le carton
Z=np.zeros((H,W),np.uint8);k=lambda q:[round((300+q[0]/6-X0)*S),round((235+q[1]/6)*S)];cv2.fillPoly(Z,[np.int32([k(q) for q in((20,1620),(235,1470),(640,1250),(900,1000),(960,1330),(660,1760),(480,1840))])],1);zz=gf(Z.astype(np.float32),1.5)[sl]
dark=B*(.30+.70*sh[...,None]);dark=np.minimum(B,np.maximum(dark,np.array([14,24,42],np.float32)));B=B*(1-zz[...,None])+dark*zz[...,None]
c=p[...,:3];al=p[...,3:];o=c*255*1.06+B*(1-al);b[sl]=o;b+=np.random.default_rng(3).normal(size=(H,W,1))*2
o=b.clip(0,255).astype(np.uint8);cv2.imwrite('olv2.png',o);cv2.imwrite('k1.png',cv2.resize(o[400:1020,230:850],None,fx=1.7,fy=1.7,interpolation=cv2.INTER_CUBIC))
