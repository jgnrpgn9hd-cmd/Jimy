import cv2,numpy as np,subprocess,sys
from scipy.interpolate import PchipInterpolator as Pc
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1
from concurrent.futures import ProcessPoolExecutor as P
U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/'
W,VH=1080,1920;TS=1920;GH=1350;WH=TS+GH;FPS=30;DUR=9;NF=FPS*DUR
a=cv2.imread(U+'e592ba33-image.png');a=cv2.fastNlMeansDenoisingColored(a,None,2.5,4,5,15)
ys=Pc([0,385,1000,TS+40],[0,262,680,1103])(np.arange(TS+40)).astype(np.float32);xs=(np.arange(W)/W*736).astype(np.float32)
A=cv2.remap(a,np.tile(xs,(TS+40,1)),np.tile(ys[:,None],(1,W)),cv2.INTER_CUBIC).astype(np.float32);A+=.4*(A-cv2.GaussianBlur(A,(0,0),2))
b=cv2.imread(U+'c935badd-image.png');b=cv2.fastNlMeansDenoisingColored(b,None,2.5,4,5,15);G=cv2.resize(b,(W,GH),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);G+=.4*(G-cv2.GaussianBlur(G,(0,0),2))
# contour du filet
HA=TS+40;L=np.zeros(HA);R=np.zeros(HA)
Y0=400;lo,hi=390,790
for y in range(Y0,HA):
    r=A[y];k=np.where((r[:,2]>112)&(r[:,0]<r[:,2]*.75))[0];k=k[(k>lo)&(k<hi)]
    if len(k)>10:L[y],R[y]=k[0],k[-1];lo,hi=k[0]-14,k[-1]+14
    else:L[y],R[y]=L[y-1],R[y-1]
L[Y0:]=g1(L[Y0:],7);R[Y0:]=g1(R[Y0:],7);L[:Y0]=L[Y0];R[:Y0]=R[Y0];cen=(L+R)/2;hwd=(R-L)/2
print('filet bas',L[-1],R[-1])
yy,xx=np.mgrid[0:HA,0:W].astype(np.float32);T=(xx-cen[:,None])/hwd[:,None]
Ms=np.clip((1-np.abs(T))*hwd[:,None]/3,0,1)*np.clip((yy-Y0)/110,0,1);Ms=Ms.astype(np.float32)
x0,x1=int(L[Y0:].min())-6,int(R[Y0:].max())+6
rng=np.random.default_rng(4);NL=700
N=gf(rng.normal(size=(NL,101)),(46,3.4),mode='wrap');N/=N.std();N2=gf(rng.normal(size=(NL,101)),(22,2.2),mode='wrap');N2/=N2.std()
def filet(t):
    sl=np.s_[:,x0:x1];y=yy[sl];tt=T[sl];out=0
    for k in(0,.5):
        ph=(t*1.1+k)%1;w=1-abs(2*ph-1);v=(ph-.5)*np.clip((y-Y0)/260,0,1)*190
        sy=np.clip(y-v,Y0-5,HA-2);sx=np.interp(sy,np.arange(HA),cen)+tt*np.interp(sy,np.arange(HA),hwd)
        out=out+w*cv2.remap(A,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR)
    u=np.clip((tt+1)*50,0,100).astype(np.float32)
    # la vitesse augmente vers le bas
    s=(y-Y0);c=np.sqrt(np.clip(s,0,None)+60)*36
    n=cv2.remap(N.astype(np.float32),u,((c-t*900)%NL).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    n2=cv2.remap(N2.astype(np.float32),u,((c*1.3-t*1250)%NL).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    n=n*np.clip(.3+s/900,0,1);out=out*(1+.05*n+.022*n2*np.clip(s/900,0,1))[...,None]
    sp=np.clip(n-1.15,0,1)[...,None]*.55*np.clip(1-tt**2,0,1)[...,None];out=out+(np.array([190,246,252],np.float32)-out)*sp
    f=A.copy();m=Ms[sl][...,None];f[sl]=f[sl]*(1-m)+out*m;return f
gy,gx=np.mgrid[0:GH,0:W].astype(np.float32)
BU=[(317,238,24),(688,311,37),(483,276,26),(210,336,41),(123,292,24),(548,243,16)]
rb=np.random.default_rng(11);BB=[(rb.integers(0,len(BU)),rb.uniform(60,1020),rb.uniform(0,1),rb.uniform(.55,1.35),rb.uniform(90,210),rb.uniform(0,6.3)) for _ in range(24)]
def bain(t,ti):
    d=np.hypot(gx-760,gy-960);an=np.sin(t*.55)*.055*np.exp(-(d/620)**2)
    ca,sa=np.cos(an),np.sin(an);X=760+(gx-760)*ca-(gy-960)*sa;Y=960+(gx-760)*sa+(gy-960)*ca
    X+=9*np.sin(gy/150+t*1.5)+5*np.sin((gx+gy)/83-t*2.1);Y+=9*np.sin(gx/170-t*1.3)+5*np.sin((gx-gy)/97+t*1.9)
    k=1.035;X=(X-540)/k+540;Y=(Y-675)/k+675
    f=cv2.remap(G,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    ca=(np.sin(gx/61+t*1.7+np.sin(gy/95+t))*np.sin(gy/73-t*1.4+np.sin(gx/88-t*.8)));f*=(1+.07*np.clip(ca,0,1)**2)[...,None]
    for i,x,p,s,v,o in BB:
        cx,cy,r=BU[i];rr=int(r*s);y=GH+80-((p*(GH+200)+v*t)%(GH+200))
        if y<30:continue
        x=x+14*np.sin(t*2+o);q=G[cy-r-4:cy+r+4,cx-r-4:cx+r+4];n=2*rr+8
        q=cv2.resize(q,(n,n),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);v2,u2=np.mgrid[0:n,0:n];m=np.clip((rr-np.hypot(u2-n/2+.5,v2-n/2+.5))/2.5,0,1)*np.clip((y-30)/40,0,1)
        X0,Y0_=int(x-n/2),int(y-n/2);a0,a1=max(0,X0),min(W,X0+n);b0,b1=max(0,Y0_),min(GH,Y0_+n)
        if a1<=a0 or b1<=b0:continue
        mm=m[b0-Y0_:b1-Y0_,a0-X0:a1-X0][...,None];f[b0:b1,a0:a1]=f[b0:b1,a0:a1]*(1-mm)+q[b0-Y0_:b1-Y0_,a0-X0:a1-X0]*mm
    # le filet entre dans le bain
    c=cen[-1]+gy*.0+10*np.sin(gy/70-t*5)*np.clip(gy/200,0,1);w=hwd[-1]*(1+gy/190)+4*np.sin(gy/31-t*9);u=(gx-c)/w
    al=np.exp(-np.abs(u)**2.6*1.2)*np.clip(1-gy/520,0,1)**1.3*.92
    pc=np.array([28,205,222],np.float32)*(1+.10*np.sin(gy/19-t*14+u*2)*np.exp(-gy/260))[...,None];f=f*(1-al[...,None])+pc*al[...,None]
    return f
def ease(x):x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
grain=[np.random.default_rng(i).normal(size=(VH,W,1)).astype(np.float32)*1.5 for i in range(4)]
def img(i):
    t=i/FPS;cam=ease((t-1.5)/4.3)*(WH-VH);c0=int(cam);fr=cam-c0
    w=np.zeros((VH+1,W,3),np.float32)
    F=filet(t);n=min(VH+1,HA-c0)
    if n>0:w[:n]=F[c0:c0+n]
    if c0+VH+1>TS-30:
        B=bain(t,i);X=np.arange(W,dtype=np.float32);dx=np.abs(X-cen[-1])
        s=TS+7*np.sin(X/95+t*2.2)+5*np.sin(X/51-t*3.1)+13*np.exp(-dx/95)*np.sin(dx/15-t*11)-16*np.exp(-(dx/62)**2)+34*(1-ease(t/2.2))
        Yw=(np.arange(VH+1)+c0)[:,None].astype(np.float32);D=Yw-s[None]
        gi=np.clip(np.arange(VH+1)+c0-TS+20,0,GH-1);bb=B[gi];m=np.clip(D+.5,0,1)[...,None]
        w=w*(1-m)+bb*m
        li=np.exp(-((D-3)/3.2)**2)[...,None]*.85;w=w+(np.array([185,250,250],np.float32)-w)*li
        w*=(1-.38*np.exp(-np.clip(D-6,0,None)/26)*(D>0))[...,None];w*=(1-.45*np.exp(-np.clip(-D,0,None)/40)*(D<0))[...,None]
    w=w[:VH]*(1-fr)+w[1:]*fr+grain[i%4];return w.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        fs=[int(x) for x in sys.argv[1:]];cv2.imwrite('wow.jpg',np.hstack([img(i) for i in fs]));sys.exit()
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{VH} -r {FPS} -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -movflags +faststart wow_muet.mp4'.split(),stdin=subprocess.PIPE)
    with P(4) as ex:
        for f in ex.map(img,range(NF),chunksize=4):p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
