import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;N=int(15*sr);rng=np.random.default_rng(3)
L=np.zeros(N+sr*3);R=np.zeros_like(L)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def hp(x,a): return sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def put(x,t,g=1,pan=0):
    i=int(t*sr);n=min(len(x),len(L)-i)
    if n>0: L[i:i+n]+=x[:n]*g*np.cos((pan+1)*np.pi/4);R[i:i+n]+=x[:n]*g*np.sin((pan+1)*np.pi/4)
from functools import lru_cache
def ks(f,dur,br):
    # corde pincée, avec accord fin et position d'attaque
    n=int(dur*sr);P=sr/f;S=.5*(1-br)  # filtre: (1-S)x0+S x1
    D=P-S;M=int(D-.3);fr=D-M;C=(1-fr)/(1+fr);ro=.001**(P/sr/(1.9*(180/f)**.45+.5))
    e=rng.uniform(-1,1,M+2);e=lp(e,1800+br*5200);pp=int(M*.16);e=e-np.roll(e,pp);e/=np.abs(e).max()
    y=np.zeros(n+M+3);y[:M+2]=0
    ex=np.zeros(n+M+3);ex[:len(e)]=e
    ap=0.;px=0.;Y=y.tolist();E=ex.tolist()
    for i in range(M+2,n+M+3):
        x=(1-S)*Y[i-M]+S*Y[i-M-1];a=C*x+px-C*ap;px=x;ap=a;Y[i]=E[i-M-2]+ro*a if i-M-2<len(E) else ro*a
    y=np.array(Y[M+2:]);f2=min(int(.03*sr),len(y));y[-f2:]*=np.linspace(1,0,f2);return y
@lru_cache(None)
def note(m,br,v): return ks(440*2**((m-69)/12),2.6,br)
def nt(m,t,g,br=.55,du=2.5,pan=0):
    x=note(m,br,int(rng.integers(3)))[:int(du*sr)].copy();k=min(int(.04*sr),len(x));x[-k:]*=np.linspace(1,0,k);put(x,t,g,pan)
CH={'Am':[45,52,57,60,64],'G':[43,47,50,55,59,67],'F':[41,48,53,57,60,65],'E':[40,47,52,56,59,65],'Am2':[45,52,57,60,64,69]}
def strum(c,t,g,up=False,du=.5,sp=.011,br=.6):
    ns=CH[c];ns=ns[::-1][:4] if up else ns
    for k,m in enumerate(ns): nt(m,t+k*sp,g*(.8+.4*rng.random()),br,du,(k-2.5)*.07)
def clap(t,g=1,pan=0):
    n=int(.13*sr);x=np.zeros(n)
    for d in(0,.006,.013):
        j=int((d+rng.uniform(0,.002))*sr);w=rng.normal(size=n-j)*np.exp(-np.arange(n-j)/sr*(75 if d>.01 else 260));x[j:]+=w
    x=bp(x,900,4200)+.5*bp(x,1300,2100);put(x/np.abs(x).max(),t,g*.42,pan)
def kick(t,g=1):
    n=int(.32*sr);u=np.arange(n)/sr;x=np.sin(2*np.pi*(62*u+38*(1-np.exp(-u*32))/32))*np.exp(-u*13)+.25*lp(rng.normal(size=n),900)*np.exp(-u*90);put(x,t,g*.75)
def slap(t,g=1):
    n=int(.16*sr);u=np.arange(n)/sr;x=bp(rng.normal(size=n),500,3800)*np.exp(-u*42)+.5*np.sin(2*np.pi*210*u)*np.exp(-u*45);put(x/np.abs(x).max(),t,g*.32,.15)
def lame(t,g=1,d=.55):
    # la lame : souffle rapide puis métal
    n=int(d*sr);u=np.arange(n)/sr;w=rng.normal(size=n);x=bp(w,2500,9000)*np.exp(-((u-.05)/.04)**2)*.9
    for f,a in((3150,1),(4720,.7),(6480,.55),(8210,.35)): x+=a*.16*np.sin(2*np.pi*f*(1+.012*u)*u+rng.random()*6)*np.exp(-u*(9+f/1500))*(1-np.exp(-u*70))
    put(x,t-.04 if t>.04 else 0,g*.32,-.25)
# intro : guitare seule, tendue
lame(0,1.25,.9)
for t,m,g in[(.12,45,.62),(.5,64,.5),(.75,65,.42),(1,64,.5),(1.25,60,.4),(1.5,59,.46),(1.75,57,.4),(2,56,.52),(2.25,59,.42),(2.5,64,.5)]: nt(m,t,g,.62,2.2,.05)
nt(40,2,.55,.5,1)
for k,t in enumerate([2.625,2.6875,2.75,2.8125,2.875,2.9375]): strum('E',t,.11+.035*k,k%2==1,.12,.004,.75)
# rumba
def bar(t0,c,nb=16,full=1):
    pat={0:(1,0),3:(.62,1),4:(.35,0),6:(.85,0),8:(.45,0),10:(.8,1),12:(.72,0),14:(.75,1)}
    for s,(g,u) in pat.items():
        if s<nb: strum(c,t0+s*.125+(.004 if s%2 else 0),.24*g*full,bool(u),.42 if s in(0,6,12) else .22)
    for s in(0,6,8,14):
        if s<nb: kick(t0+s*.125,1 if s in(0,8) else .65)
    for s in(4,12):
        if s<nb: slap(t0+s*.125)
    for s in range(nb):
        if s%4==2: clap(t0+s*.125,1,-.4);clap(t0+s*.125+.008,.7,.45)
        elif s%4==3: clap(t0+s*.125,.4,.5)
    for s,m in {0:CH[c][0],6:CH[c][0]+7,10:CH[c][0]}.items():
        if s<nb: nt(m,t0+s*.125,.42,.3,.7)
bar(3,'Am');bar(5,'G');bar(7,'F')
# petite mélodie par-dessus
for t,m in[(5.5,71),(5.75,69),(6,67),(6.5,67),(6.75,69),(7,69),(7.5,72),(7.75,71),(8,69),(8.25,67),(8.5,65),(8.75,64)]: nt(m,t,.40,.7,.8,.2)
# les coups de couteau : tout accentue
for k,t in enumerate([9,9.5,10,10.5]): strum('E' if k%2==0 else 'F',t,.30,False,.42);kick(t,1.1);clap(t,.9,-.3);clap(t+.25,1,.35);clap(t+.375,.6,-.35)
for k in range(8): strum('E',11+k*.0625,.11+.022*k,k%2==1,.12,.004,.78)
for t in(11,11.125,11.25,11.375): clap(t,.55+.1*(t-11)*4,.2)
# fin : accord ouvert puis la guitare seule
strum('Am2',11.5,.36,False,2.5,.02,.65);kick(11.5,1.3);clap(11.5,1.1,0);nt(33+12,11.5,.6,.4,2.5)
for t,m,g in[(12.5,64,.40),(12.75,65,.34),(13,64,.40),(13.25,60,.34),(13.5,59,.38),(13.75,57,.46)]: nt(m,t,g,.6,1.4,.1)
strum('Am2',14,.2,False,1.5,.035,.5)
for t in(3,5,7,9,9.5,10,10.5,11.5): lame(t,.8 if t<9 or t>11 else .55,.4)
# caisse de guitare et pièce
def corps(x): return x*.75+.55*bp(x,85,130)+.5*bp(x,180,270)+.2*bp(x,380,560)
M=np.stack([corps(L),corps(R)])
u=np.arange(int(1.3*sr))/sr
ir=[hp(lp(rng.normal(size=len(u)),5200),220)*np.exp(-u*5.2)*(1-np.exp(-u*160)) for _ in(0,1)]
wet=np.stack([fftconvolve(M[k],ir[k]/np.sqrt((ir[k]**2).sum()))[:M.shape[1]] for k in(0,1)])
M=(M+.20*wet)[:,:N];M=np.stack([hp(m,38) for m in M])
M/=np.percentile(np.abs(M),99.7);M=np.tanh(M*1.05)*.86
f=int(.5*sr);M[:,-f:]*=np.linspace(1,0,f)**1.5
wavfile.write('son.wav',sr,(M.T*32767).astype(np.int16));print(M.shape,np.abs(M).max())
# contrôle de justesse
for m in(45,64,71):
    y=note(m,.6,0)[4800:4800+48000];s=np.abs(np.fft.rfft(y*np.hanning(len(y)),1<<20));fq=440*2**((m-69)/12);i0=int(fq*.94*(1<<20)/sr);i1=int(fq*1.06*(1<<20)/sr);pk=(i0+s[i0:i1].argmax())*sr/(1<<20);print(m,'écart',round(1200*np.log2(pk/fq),1),'cents')
