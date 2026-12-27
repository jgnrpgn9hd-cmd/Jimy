# python3 fait.py : 1080x1350, jamais agrandi, petit logo (logos rendus par serie-2/fait.py)
import cv2,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__));N=H+'/../photos-nettes/';S='/tmp/claude-0/s/235209592962/scratchpad/'
def logo(a,n,lo,po):
    g=cv2.imread(S+'pub/'+lo+'.png',-1).astype(float);gh,gw=g.shape[:2];X=52 if po=='bg' else 1080-gw-52;Y=1350-gh-44
    al=g[...,3:]/255;a[Y:Y+gh,X:X+gw]=a[Y:Y+gh,X:X+gw]*(1-al)+g[...,:3]*al;cv2.imwrite(f'{H}/{n}.png',a)
def coupe(f,cx=.5,cy=.5,k=1):
    a=cv2.imread(f);h,w=a.shape[:2];ch=int(min(h,w*1.25)*k);cw=int(ch*.8);assert cw>=1080,(f,cw);x=int(np.clip(w*cx-cw/2,0,w-cw));y=int(np.clip(h*cy-ch/2,0,h-ch))
    return cv2.resize(a[y:y+ch,x:x+cw],(1080,1350),interpolation=cv2.INTER_AREA)
logo(cv2.imread(S+'cat/v.png'),'2-bouteilles-vertes','logo','bd')
logo(coupe(N+'09-planche.jpg'),'1-planche','logo-clair','bd')
# bouchon : on prolonge le fond deja flou en haut et en bas
a=cv2.imread(S+'matilla/img/'+[f for f in os.listdir(S+'matilla/img') if 'ceramica-06' in f][0]);a=a[:,410:1490];print(a.shape)
b=cv2.copyMakeBorder(a,75,75,0,0,cv2.BORDER_REFLECT_101);c=cv2.GaussianBlur(b,(0,0),30);m=np.zeros((1350,1,1));m[:75]=1;m[-75:]=1;m[75:135,0,0]=np.linspace(1,0,60);m[-135:-75,0,0]=np.linspace(0,1,60)
logo((b*(1-m)+c*m).astype(np.uint8),'4-bouchon','logo','bd')
logo(coupe(N+'10-aperitif.jpg'),'3-plateau','logo','bd')
