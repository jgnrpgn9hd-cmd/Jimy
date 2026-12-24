import mido,subprocess,numpy as np,random,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
random.seed(5);sr=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
class Piece:
    def __init__(s): s.e=[]
    def n(s,c,m,t,d,v):
        t=max(0,t+random.uniform(-.004,.004));v=int(max(1,min(127,v+random.uniform(-5,5))));s.e+=[(t,1,mido.Message('note_on',channel=c,note=m,velocity=v)),(t+d,0,mido.Message('note_off',channel=c,note=m))]
    def cc(s,c,k,t,v): s.e.append((t,0,mido.Message('control_change',channel=c,control=k,value=int(v))))
    def save(s,f,prog):
        mf=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000))
        for c,(p,vol,pan,rev) in prog.items():
            if c!=9: tr.append(mido.Message('program_change',channel=c,program=p))
            for k,v in((7,vol),(10,pan),(91,rev)): tr.append(mido.Message('control_change',channel=c,control=k,value=v))
        pt=0
        for t,_,m in sorted(s.e,key=lambda x:(x[0],x[1])):
            k=int(round(t*1920));tr.append(m.copy(time=k-pt));pt=k
        mf.save(f)
def roll(p,c,ns,t,v,d=1.5,sp=.016,up=False):
    for k,m in enumerate(ns[::-1] if up else ns): p.n(c,m,t+k*sp,d,v-(0 if not up else 8)+k)
NY,BA,ST,G2=0,1,2,3

from scipy.signal import fftconvolve
def souffle(M,t,g):
    n=int(.3*sr);u=np.arange(n)/sr;x=sosfilt(butter(2,[1800,8500],'band',fs=sr,output='sos'),rng.normal(size=n))*np.exp(-((u-.09)/.045)**2);i=max(0,int((t-.09)*sr))
    M[i:i+n,0]+=x*g;M[i:i+n,1]+=np.roll(x,200)*g
P=Piece();G,H,B_,L2=0,1,2,3  # guitare rythme, 2e guitare, basse, guitare solo
q=.25 # un temps ; 12 temps = 3 s, accents 0 3 6 8 10
CH={'A':[45,52,57,61,64],'Bb':[46,53,58,62,64],'C':[48,52,55,60,64],'Dm':[45,50,57,62,65],'Gm':[43,50,55,58,62,67],'Ab9':[45,52,58,61,64]}
def ras(c,t,v,d=.3,n=1,ch=G):
    # rasgueado : n coups serrés qui finissent sur le temps
    ns=CH[c]
    for k in range(n):
        tt=t-(n-1-k)*.055;last=k==n-1
        for j,m in enumerate(ns if k%2==(n-1)%2 else ns[::-1][:4]): P.n(ch,m,tt+j*.0055,d if last else .05,min(126,v-(0 if last else 26-5*k)))
def bat(c,t,v,up=False,d=.08): 
    for j,m in enumerate((CH[c][::-1][:3] if up else CH[c][-4:])): P.n(G,m,t+j*.005,d,v)
def compas(t0,ch,v=100,sans=()):
    acc={0:1,3:.92,6:.92,8:.96,10:1.05}
    for b in range(12):
        t=t0+b*q;c=ch[b]
        if b in sans: continue
        if b in acc: ras(c,t,int(v*acc[b]+8),.26,3 if b in(3,10,0) else 2);P.n(B_,CH[c][0]-(12 if CH[c][0]>45 else 0),t,.3,108)
        else: bat(c,t,int(v*.74))
        bat(c,t+q/2,int(v*(.80 if b%3!=1 else .6)),True)
def run(ns,t,d=q/3,v=100,ch=L2):
    for k,m in enumerate(ns): P.n(ch,m,t+k*d,d*1.25,v+(10 if k%3==0 else 0)+k//4)
A7='A A A Bb Bb Bb A A A A A A'.split()
# 0-3 : attaque directe
ras('A',.03,122,.5,1);ras('A',.03,104,.5,1,H);P.n(B_,33,.03,.6,118)
run([76,77,76,74,73,74,73,70,69],.75,v=98);ras('Bb',1.5,116,.3,3);ras('Bb',1.5,96,.3,2,H);P.n(B_,34,1.5,.4,114)
run([70,69,67,65,64,65],1.5+q/1.5,v=98)
ras('Bb',2,116,.25,2);P.n(B_,34,2,.3,114);bat('Bb',2.125,80,True);bat('A',2.25,84);bat('A',2.375,84,True)
ras('A',2.5,124,.42,4);ras('A',2.5,104,.4,2,H);P.n(B_,33,2.5,.4,118)
# 3-6 et 6-9
compas(3,A7,118);compas(6,'Dm Dm Dm C C C Bb Bb Bb A A A'.split(),118)
run([69,70,73,74,76,77],3.75,v=100);run([79,77,76],4.25,v=104);run([77,76,74,73,74,76],4.5,v=102);run([74,73,70,69,70,69],5.5,v=104)
run([74,77,81],6,v=108);run([79,77,76,77,79,81],6.25,v=106);run([79,77,76,74,76,72],6.75,v=106);run([74,72,70,74,77,74],7.25,v=106);run([76,74,73,70,73,76],8,v=108);ras('A',8.5,118,.22,4,H)
ras('C',7,124,.3,2);ras('C',7,108,.3,1,H);P.n(B_,36,7,.35,118);ras('Bb',5,120,.3,2,H)
# 9-12 : les produits, un accord par image
for t,c,m in[(9,'Dm',77),(9.5,'C',76),(10,'Bb',74),(10.5,'A',73)]:
    ras(c,t,124,.2,1);ras(c,t,108,.2,1,H);P.n(B_,CH[c][0]-(12 if c!='A' and c!='Dm' else 0) if c!='Dm' else 38,t,.35,120)
    bat(c,t+q/2,86,True);ras(c,t+q,104,.12,1);bat(c,t+q*1.5,96,True)
    run([m+12-12,m+3 if c!='A' else 76,m+7 if c!='A' else 79],t+q,v=108)
for k in range(12): 
    for j,m in enumerate(CH['A' if k>5 else 'Ab9'][::1 if k%2==0 else -1]): P.n(G,m,10.875+k*.052+j*.004,.05,66+k*5)
ras('A',11.5,126,.5,1);ras('A',11.5,112,.5,1,H);P.n(B_,33,11.5,.6,122)
# 12-15 : la fin, qui claque
compas(12,'A A A Bb Bb Bb Bb Bb A A A A'.split(),112,(9,10,11));run([81,79,77,76,77,76,74,73,74,73,70,69,70,69,67,65,64,65],12.75,v=104)
run([64,65,68-1,69,70,73],14,q/3,108);ras('A',14.5,126,.34,4);ras('A',14.5,114,.34,1,H);P.n(B_,33,14.5,.4,124)
P.save('f.mid',{G:(24,112,50,22),H:(24,78,92,26),B_:(32,78,64,8),L2:(24,121,72,30)})
subprocess.run(['fluidsynth','-ni','-q','-R','1','-C','0','-g','0.6','-r',str(sr),'-F','f.raw.wav',SF,'f.mid'],check=True,capture_output=True)
M=wavfile.read('f.raw.wav')[1].astype(float)/32768;M=np.vstack([M,np.zeros((sr*15,2))])[:15*sr];M/=np.percentile(np.abs(M),99.9)
rng=np.random.default_rng(4);D=np.zeros((sr*16,2))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def put(x,t,g,pan=0):
    i=max(0,int((t+rng.uniform(-.003,.003))*sr));x=x[:len(D)-i];D[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4);D[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)
def palma(t,g,claire=True):
    # deux personnes qui tapent, jamais tout à fait ensemble
    for pan in(-.6,.55):
        n=int(.09*sr);u=np.arange(n)/sr;f=rng.uniform(.9,1.12);w=rng.normal(size=n)
        x=bp(w,1300*f,3600*f)*np.exp(-u*85)+.8*bp(w,(2100 if claire else 750)*f,(2900 if claire else 1200)*f)*np.exp(-u*55)+.5*rng.normal(size=n)*np.exp(-u*700)
        put(x/np.abs(x).max(),t+rng.uniform(0,.009),g*.17,pan)
def cajon(t,g,grave=True):
    n=int(.26*sr);u=np.arange(n)/sr;w=rng.normal(size=n)
    x=np.sin(2*np.pi*(78*u+1.5*(1-np.exp(-u*45))))*np.exp(-u*17)+.35*bp(w,300,1600)*np.exp(-u*70) if grave else bp(w,900,6500)*np.exp(-u*34)+.5*np.sin(2*np.pi*235*u)*np.exp(-u*40)+.35*bp(w,3000,9000)*np.exp(-u*20)
    put(x/np.abs(x).max(),t,g*(.5 if grave else .46),0 if grave else .12)
def talon(t,g):
    n=int(.09*sr);u=np.arange(n)/sr;f=rng.uniform(.96,1.04);x=np.sin(2*np.pi*165*f*u)*np.exp(-u*60)+.6*np.sin(2*np.pi*640*f*u)*np.exp(-u*110)+.7*bp(rng.normal(size=n),1200,5200)*np.exp(-u*170)
    put(x/np.abs(x).max(),t,g*.5,-.15)
for c in range(5):
    t0=c*3
    for b in range(12):
        t=t0+b*q
        if t>14.6: break
        if c==0 and b<2: continue
        a=b in(0,3,6,8,10);palma(t,.95 if a else .35,a)
        if t+q/2<14.45 and not(c==0 and b<3): palma(t+q/2,.38,False)
    if c in(1,2,4):
        for b in(0,6,7.5,10): 
            if t0+b*q<14.6: cajon(t0+b*q,1 if b!=7.5 else .6)
        for b in(3,5.5,8,11): 
            if t0+b*q<14.3: cajon(t0+b*q,.9 if b!=5.5 else .55,False)
        for b in(1.5,2.5,4.5,9.5): cajon(t0+b*q,.25,False)
for t in(.03,1.5,2,2.5,5,7,9,9.5,10,10.5,11.5,14.5): cajon(t,1.15);cajon(t,.8,False);talon(t,1.1);palma(t,1)
for a,b,n in((2.5+q,3,6),(4.75,5,3),(8.5,9,6),(10.75,11.5,14),(14.0,14.5,8)):
    for k in range(n): talon(a+(b-a)*k/n,.45+.55*k/n)
for t in(9.25,9.375,9.75,9.875,10.25,10.375): talon(t,.75)
D=D[:15*sr]
# petite pièce en bois autour de tout le monde
u=np.arange(int(.55*sr))/sr;ir=np.stack([sosfilt(butter(2,[250,6500],'band',fs=sr,output='sos'),rng.normal(size=len(u)))*np.exp(-u*11) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
D=D+.16*np.stack([fftconvolve(D[:,j],ir[:,j])[:len(D)] for j in(0,1)],1)
hf=np.stack([sosfilt(butter(1,1000,'high',fs=sr,output='sos'),M[:,j]) for j in(0,1)],1);lf=np.stack([sosfilt(butter(1,160,'low',fs=sr,output='sos'),M[:,j]) for j in(0,1)],1)
M=M+1.5*hf-.5*lf
from scipy.ndimage import maximum_filter1d
def env(x,ms): return sosfilt(butter(1,1000/ms/6.28,'low',fs=sr,output='sos'),x)
e=np.abs(M).mean(1);fa=env(maximum_filter1d(e,96),4)+1e-4;sl=env(maximum_filter1d(e,96),110)+1e-4
g=np.clip((fa/sl)**1.25,.4,1.9);nv=np.clip((.16/(sl+.02))**.45,.6,1.7);M=M*(g*nv)[:,None]
M/=np.percentile(np.abs(M),99.9);print('guitare/percus rms',np.sqrt((M**2).mean()).round(3),np.sqrt((D**2).mean()).round(3))
M/=np.sqrt((M**2).mean());D/=np.sqrt((D**2).mean());X=M*1.0+D*.40
for t in(3,5,7,11.5): souffle(X,t,.07)
f=int(.22*sr);X[-f:]*=np.linspace(1,0,f)[:,None];X=np.stack([sosfilt(butter(2,38,'high',fs=sr,output='sos'),X[:,j]) for j in(0,1)],1);X=np.tanh(X/np.percentile(np.abs(X),99.7)*1.25);X/=np.abs(X).max()*1.05
wavfile.write('f.wav',sr,(X*32767).astype(np.int16))
