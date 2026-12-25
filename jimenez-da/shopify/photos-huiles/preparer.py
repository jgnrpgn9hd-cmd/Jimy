import cv2,numpy as np,glob
U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/';O='/home/user/Jimy/jimenez-da/shopify/photos-huiles/'
R=lambda n:cv2.imread(glob.glob(U+n+'*')[0]).astype(np.float32)
def out(n,a,N=1400):
    a=cv2.resize(a,(N,N),interpolation=cv2.INTER_LANCZOS4 if a.shape[0]<N else cv2.INTER_AREA)
    a=a+.25*(a-cv2.GaussianBlur(a,(0,0),1.4));cv2.imwrite(O+n+'.jpg',a.clip(0,255).astype(np.uint8),[1,92]);T.append(cv2.resize(a.clip(0,255).astype(np.uint8),(460,460)))
def pad(a,t,b,l,r,k=41):
    h,w=a.shape[:2];q=cv2.copyMakeBorder(a,t,b,l,r,cv2.BORDER_REPLICATE)
    s=cv2.GaussianBlur(q,(0,0),14);n=np.random.default_rng(1).normal(size=q.shape[:2]+(1,))*1.2
    m=np.zeros(q.shape[:2],np.float32);m[t:t+h,l:l+w]=1;d=cv2.distanceTransform((m>0).astype(np.uint8),cv2.DIST_L2,5);m=np.clip(d/k,0,1)[...,None]
    return q*m+(s+n)*(1-m)
T=[]
BG=np.array([215,231,243.])/255
def port(n,a,W=1300,H=2000):
    a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);a=a+.45*(a-cv2.GaussianBlur(a,(0,0),2.2));a+=np.random.default_rng(4).normal(size=(H,W,1))*1.6
    a=a.clip(0,255).astype(np.uint8);cv2.imwrite(O+n+'.jpg',a,[1,91]);T.append(cv2.resize(a,(368,566),interpolation=cv2.INTER_AREA))
def beige(a,lo):
    h,w=a.shape[:2];g=np.clip(a*255/lo,0,255)/255;v=1-.07*np.clip(np.hypot((np.mgrid[0:h,0:w][1]-w/2)/w,(np.mgrid[0:h,0:w][0]-h/2)/h)-.25,0,1)*2;return g*BG*255*v[...,None]
a=R('cca83b56');port('huile-arbequina-1',a[:,127:958])
a=R('d8d4d2a5');yy=np.clip((np.arange(a.shape[0])-944)/52,0,1)[:,None,None];a=a*(1-yy)+252*yy;port('huile-verte-1',beige(a[140:1052,319:912],247))
cv2.imwrite('zz.png',T[-1])
