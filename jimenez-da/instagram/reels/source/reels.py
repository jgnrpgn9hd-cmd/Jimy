# python3 reels.py <dossier-textes> <musique.wav> [apercu]
import cv2,numpy as np,subprocess,sys,os
from concurrent.futures import ProcessPoolExecutor as P
T,MU=sys.argv[1:3];S='/tmp/claude-0/s/235209592962/scratchpad/';N='/home/user/Jimy/jimenez-da/instagram/photos-nettes/';OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
W,H,FPS=1080,1920,30;BR,BQ=(18,24,42),(27,43,143)
t=1/3
# image, x centre, y centre, hauteur de coupe (0 a 1), duree en temps, texte
R={'1-jambon':(.99,[('L',0,0,0,6,'j1'),(N+'4-tapas.jpg',.70,.5,1,3,'j2'),(N+'1-jambon.jpg',.45,.62,.76,3,'j3'),
 (N+'4-tapas.jpg',.72,.70,.60,1,''),(N+'1-jambon.jpg',.45,.72,.55,1,''),(N+'4-tapas.jpg',.76,.76,.48,1,''),(N+'1-jambon.jpg',.52,.62,.5,1,''),(BR,0,0,0,5,'j4'),(BR,0,0,0,6,'fj')]),
'2-charcuterie':(2.99,[(N+'09-planche.jpg',.55,.5,1,6,'c1'),(N+'06-chorizo.jpg',.62,.5,1,6,'c2'),(N+'08-saucisson.jpg',.5,.5,1,4,'c3'),(BQ,0,0,0,5,'c4'),(BR,0,0,0,6,'fc')]),
'3-huile':(3.98,[(N+'2-olivier.jpg',.45,.5,1,6,'h1'),(N+'5-olives.jpg',.5,.5,1,4,'h2'),(N+'3-huile.jpg',.6,.5,1,4,'h3'),('B',0,0,0,7,'h4'),(BR,0,0,0,6,'fh')])}
def plan(p):
    f,cx,cy,k,n,tx=p
    if isinstance(f,tuple): im=np.full((H,W,3),f,np.uint8);mv=0
    elif f=='B':
        a=cv2.imread('/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/cca83b56-image.jpg');h=a.shape[0];y=H-h-90
        im=np.zeros((H,W,3),np.uint8);im[y:y+h]=a;xs=np.linspace(-1,1,W);rg=np.random.default_rng(1)
        lis=lambda r:np.stack([np.polyval(np.polyfit(xs,r[...,c].mean(0),3),xs) for c in range(3)],1)
        ha,ba=lis(a[:12].astype(float)),lis(a[-12:].astype(float))
        im[:y]=(ha[None]+rg.uniform(-.5,.5,(y,W,1))*2+.5).clip(0,255);im[y+h:]=(ba[None]+rg.uniform(-.5,.5,(H-y-h,W,1))*2+.5).clip(0,255)
        g=np.linspace(0,1,60)[:,None,None];im[y:y+60]=(ha[None]*(1-g)+a[:60]*g).clip(0,255);im[y+h-60:y+h]=(a[-60:]*(1-g)+ba[None]*g).clip(0,255);mv=0
    elif f=='L':
        a=cv2.imread(S+'ph/jambon-lame-grand.jpg');w=a.shape[1];a=a[:,int(w*.10):];q=1.4*W/a.shape[1];a=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
        w2,h2=int(W*1.4),int(H*1.4);im=np.zeros((h2,w2,3),np.uint8);im[:]=np.median(a[:40].reshape(-1,3),0);y=int(h2*.55-a.shape[0]*.45);n0=min(w2,a.shape[1]);k2=min(a.shape[0],h2-y);im[y:y+k2,:n0]=a[:k2,:n0];im[:,n0:]=im[:,n0-1:n0];mv=2
    else:
        a=cv2.imread(f);h,w=a.shape[:2];ch=int(min(h*k,w*16/9));cw=int(ch*9/16)
        x=int(np.clip(w*cx-cw/2,0,w-cw));y=int(np.clip(h*cy-ch/2,0,h-ch));a=a[y:y+ch,x:x+cw]
        q=min(1.5,max(1,ch/H));im=cv2.resize(a,(int(W*q),int(H*q)),interpolation=cv2.INTER_AREA if ch>H else cv2.INTER_LANCZOS4);mv=1
    return im,mv,n,tx
def rend(nom,apercu=False):
    deb,pl=R[nom];tot=sum(p[4] for p in pl)*t;fr=[]
    pipe=None if apercu else subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -ss {deb} -t {tot} -i {MU} -af afade=t=out:st={tot-.8:.3f}:d=0.8,loudnorm=I=-14:TP=-1.5 -ar 48000 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}/reel-{nom}.mp4'.split(),stdin=subprocess.PIPE)
    c=0;b=0
    for p in pl:
        im,mv,n,tx=plan(p);b+=n;fin=round(b*t*FPS);d=fin-c
        al=None
        if tx:
            g=cv2.imread(f'{T}/{tx}.png',-1).astype(np.float32);al=g[...,3:]/255;col=g[...,:3]
            if mv: om=(.74*np.clip(1-np.arange(H)/900,0,1)**1.1)[:,None,None]
        for i in ([d//2] if apercu else range(d)):
            u=i/FPS;z=(1.0 if mv==2 else 1.035)+.03*u/1.5+(.05 if mv==1 else 0)*np.exp(-u*16) if mv else 1
            q=im.shape[1]/W;M=np.float32([[z/q,0,W/2*(1-z)],[0,z/q,H/2*(1-z)]])
            f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC) if mv else im
            f=f.astype(np.float32)
            if al is not None:
                if mv==1: f*=1-om
                f=f*(1-al)+col*al
            f=f.clip(0,255).astype(np.uint8)
            fr.append(f) if apercu else pipe.stdin.write(f.tobytes())
        c=fin
    if apercu: cv2.imwrite(f'{T}/ap-{nom}.jpg',np.hstack([cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA) for f in fr]))
    else: pipe.stdin.close();pipe.wait()
    return nom,tot
if __name__=='__main__':
    ap=len(sys.argv)>3 and sys.argv[3]=='apercu'
    with P(3) as ex:
        for r in ex.map(rend,[r for r in R if len(sys.argv)<5 or r==sys.argv[4]],[ap]*3): print(r)
