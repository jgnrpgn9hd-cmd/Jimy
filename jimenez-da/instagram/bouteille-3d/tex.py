import cv2,numpy as np
z=cv2.imread('bt/c-huile-verte-1.png')[...,:3].astype(np.float32)
# deroule l'etiquette : u = angle 360, v = hauteur 0..10.4
Wt,Ht=4096,2048
def smp(im,x,y):return cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
v,u=np.mgrid[0:Ht,0:Wt];th=(u+.5)/Wt*2*np.pi-np.pi;hz=(1-(v+.5)/Ht)*10.4
x=217+202*np.sin(th);y=1050-hz*97.8+42*np.cos(th)
f=smp(z.min(-1),x,y);bg=cv2.GaussianBlur(f,(0,0),26)
m=np.clip((f-bg*.6-62)/75,0,1);m[(np.abs(th)>1.36)|(hz<.75)|(hz>6.6)]=0
cv2.imwrite('b3/lab.png',(m*255).astype(np.uint8))
n=512;v,u=np.mgrid[0:n,0:n];a=(u-n/2)/(n/2);b=(v-n/2)/(n/2)
f=smp(z.min(-1),213.5+107*a,36+22*b);m=np.clip((f-95)/90,0,1);m[np.hypot(a,b)>.86]=0;cv2.imwrite('b3/cap.png',(m*255).astype(np.uint8))
cv2.imwrite('b3/v.png',cv2.hconcat([cv2.resize(cv2.imread('b3/lab.png')[500:2048,1100:3000],(900,734)),cv2.resize(cv2.imread('b3/cap.png'),(734,734))]))
