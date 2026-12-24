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
# A : élégante, guitare arpégée, contrebasse, cordes
A=Piece()
roll(A,NY,[45,52,57,60],0,70,2.8,.03)
for t,m,d,v in[(.12,76,.9,92),(1,74,.24,78),(1.25,72,.24,76),(1.5,71,.5,80),(2,72,.24,80),(2.25,74,.24,84),(2.5,76,.5,92)]: A.n(NY,m,t,d+.35,v)
for t,m in[(.5,57),(.75,60),(1.5,52),(1.75,56),(2,40),(2.25,52),(2.5,56),(2.75,59)]: A.n(NY,m,t,1,60)
def arp(ch,t0,beats,v=62):
    pat=[0,2,3,4,3,2,1,2]
    for k in range(int(beats*4)): A.n(NY,ch[pat[k%8]],t0+k*.125,.5,v+(16 if k%8==0 else 8 if k%4==0 else 0)-(0 if k%2==0 else 6))
Am=[45,52,57,60,64];F=[41,53,57,60,65];C=[48,52,55,60,64];G=[43,50,55,59,62]
arp(Am,3,4);arp(F,5,4,64);arp(C,7,2,68);arp(G,8,2,70)
for t,m,d,v in[(3,76,.75,98),(3.75,74,.25,84),(4,72,.5,90),(4.5,71,.25,82),(4.75,72,.25,84),(5,72,.75,98),(5.75,71,.25,82),(6,69,.5,90),(6.5,72,.5,92),(7,76,.75,104),(7.75,77,.25,92),(8,79,.5,104),(8.5,77,.25,94),(8.75,74,.25,92)]: A.n(G2,m,t,d+.1,v)
for t,ch,top in[(9,[38,50,57,62,65],81),(9.5,[41,53,57,60,65],81),(10,[38,50,57,62,65],77),(10.5,[40,52,56,59,64],80)]:
    roll(A,NY,ch,t,100,.6,.012);A.n(G2,top,t,.45,108);A.n(BA,ch[0],t,.45,112)
    for k in(2,3): roll(A,NY,ch[2:],t+k*.125,72,.2,.006,k==3)
for k in range(8): A.n(NY,[64,68,71,76,71,74,76,80][k],11+k*.0625,.3,84+k*4)
roll(A,NY,[33+12,52,57,60,64,69],11.5,108,3.4,.022);A.n(BA,33,11.5,2.8,115);A.n(G2,81,11.6,1.2,100)
for t,m,v in[(12.5,76,84),(12.75,74,74),(13,72,80),(13.25,71,72),(13.5,69,84),(13.75,64,66),(14,57,64),(14.02,64,64),(14.04,69,70),(14.06,76,72)]: A.n(NY,m,t,1.2,v)
for t,m,d in[(2,40,.9),(3,45,.7),(3.75,45,.2),(4,40,.45),(4.5,45,.45),(5,41,.7),(5.75,41,.2),(6,36,.45),(6.5,41,.45),(7,36,.7),(7.75,36,.2),(8,43,.45),(8.5,38,.45)]: A.n(BA,m,t,d,104)
for t,d,ns,v in[(1.8,1.25,[52,56,64],46),(3,2,[57,64,69],54),(5,2,[53,60,69],58),(7,1,[55,64,72],64),(8,1,[55,62,71],68),(9,.5,[57,65,74],78),(9.5,.5,[57,65,72],80),(10,.5,[57,65,74],84),(10.5,1,[56,64,71,76],92),(11.5,2.8,[57,64,69,76],70)]:
    for m in ns: A.n(ST,m,t,d,v)
for t in(3,5,7,8): A.n(9,64,t,.3,84);A.n(9,35,t,.3,80)
for k in range(48): A.n(9,70,3+k*.125,.1,(44 if k%4==2 else 26)+k//6)
for t0 in(3,4,5,6,7,8):
    for d,m,v in((.375,64,52),(.5,63,62),(.75,64,58)): A.n(9,m,t0+d,.2,v)
for t in(9,9.5,10,10.5,11.5): A.n(9,35,t,.4,112);A.n(9,41,t,.4,96)
A.save('a.mid',{NY:(24,112,54,48),BA:(32,74,64,20),ST:(48,74,70,70),G2:(24,122,74,56),9:(0,92,64,36)})
# B : festive, rumba, deux guitares et des mains
B=Piece()
CH={'Am':[45,52,57,60,64],'G':[43,47,50,55,59,67],'F':[41,48,53,57,60,65],'E':[40,47,52,56,59,64]}
for k,(m,v) in enumerate([(64,92),(65,80),(64,84),(62,78),(60,86),(59,78),(60,82),(57,84),(59,84),(60,80),(62,86),(64,96)]): B.n(NY,m+12*(k>7),.0+k*.1875 if k<12 else 0,.4,v)
B.n(BA,45,0,1.4,104);B.n(BA,40,1.5,1.2,104)
for t in(.0,.75,1.5,2,2.25): B.n(9,39,t,.1,88)
for k in range(8): roll(B,NY,CH['E'][1:],2.25+k*.09375,58+k*7,.12,.005,k%2==1)
pat={0:(1,0),2:(.45,0),3:(.8,1),4:(.4,0),6:(1,0),7:(.5,1),8:(.4,0),10:(.9,1),12:(.85,0),13:(.45,0),14:(.8,1),15:(.5,0)}
def bar(t0,c):
    ch=CH[c]
    for s,(g,u) in pat.items():
        ns=ch if g>.7 else ch[2:];roll(B,NY,ns,t0+s*.125,int(44+52*g),.34 if g>.7 else .09,.009,bool(u))
        if g>.7: roll(B,G2,ch[1:],t0+s*.125+.006,int(30+44*g),.2,.007,bool(u))
    r=ch[0]
    for s,m,d in((0,r,.35),(6,r+7 if r+7<50 else r-5,.3),(8,r,.2),(12,r+12 if r<44 else r-5,.3),(14,r,.2)): B.n(BA,m,t0+s*.125,d,112)
    for s in(0,6,8,14): B.n(9,35,t0+s*.125,.2,100 if s in(0,8) else 72)
    for s,m,v in((2,62,70),(3,62,54),(4,63,88),(7,64,64),(10,62,70),(11,62,54),(12,63,92),(15,64,68)): B.n(9,m,t0+s*.125,.15,v)
    for s in(2,6,10,14): B.n(9,39,t0+s*.125,.1,104)
    for s in(3,11): B.n(9,39,t0+s*.125,.1,60)
    for s in range(16): B.n(9,70,t0+s*.125,.08,50 if s%4==0 else 30)
bar(3,'Am');bar(5,'G');bar(7,'F')
for t,m,d,v in[(3.5,76,.2,100),(3.75,77,.12,90),(3.875,76,.12,90),(4,74,.25,96),(4.25,72,.25,94),(4.5,74,.25,96),(4.75,71,.25,96),(5.5,74,.2,100),(5.75,76,.12,90),(5.875,74,.12,90),(6,72,.25,96),(6.25,71,.25,94),(6.5,72,.25,96),(6.75,69,.25,96),(7.25,69,.12,96),(7.375,71,.12,96),(7.5,72,.25,102),(7.75,74,.12,96),(7.875,72,.12,94),(8,71,.25,98),(8.25,69,.25,96),(8.5,68,.25,100),(8.75,71,.25,102)]: B.n(4,m,t,d+.12,v)
for t,c in[(9,'E'),(9.5,'F'),(10,'G'),(10.5,'F')]:
    roll(B,NY,CH[c],t,112,.4,.01);roll(B,G2,CH[c][1:],t+.006,92,.3,.008);B.n(BA,CH[c][0],t,.4,118);B.n(9,35,t,.3,116);B.n(9,39,t,.1,112)
    for d,v in((.25,100),(.375,74)): B.n(9,39,t+d,.1,v);roll(B,NY,CH[c][2:],t+d,80,.1,.006,True)
for k in range(8): roll(B,NY,CH['E'],11+k*.0625,72+k*6,.1,.004,k%2==1);B.n(9,39,11+k*.0625,.05,52+k*7) if k%2==0 else 0
roll(B,NY,[45,52,57,60,64,69],11.5,120,.5,.012);roll(B,G2,[52,57,60,64],11.506,96,.4,.01);B.n(BA,33,11.5,.6,120);B.n(9,35,11.5,.4,120);B.n(9,39,11.5,.1,118)
for t0 in(12,13):
    for s,v in((0,1),(3,.75),(6,.95)): roll(B,NY,CH['Am' if t0==12 else 'E'],t0+s*.125,int(76*v+10),.3,.009,s==3)
    for s in(2,3,6): B.n(9,39,t0+s*.125,.1,90 if s!=3 else 58)
    B.n(BA,45 if t0==12 else 40,t0,.5,104);B.n(9,35,t0,.3,90)
for k,m in enumerate([76,77,76,74,72,71,72,69]): B.n(4,m,13+k*.125,.25,88+k)
roll(B,NY,[45,52,57,60,64,69],14,116,1,.014);B.n(BA,33,14,.9,118);B.n(9,35,14,.4,116);B.n(9,39,14,.1,116)
B.save('b.mid',{NY:(24,112,48,34),BA:(32,80,64,14),G2:(25,62,86,34),4:(24,124,72,44),9:(0,104,64,30)})
rng=np.random.default_rng(1)
def souffle(M,t,g):
    n=int(.3*sr);u=np.arange(n)/sr;x=sosfilt(butter(2,[1800,8500],'band',fs=sr,output='sos'),rng.normal(size=n))*np.exp(-((u-.09)/.045)**2);i=max(0,int((t-.09)*sr))
    M[i:i+n,0]+=x*g;M[i:i+n,1]+=np.roll(x,200)*g
for k in'ab':
    subprocess.run(['fluidsynth','-ni','-q','-R','1','-C','0','-g','0.7','-r',str(sr),'-F',k+'.raw.wav',SF,k+'.mid'],check=True,capture_output=True)
    M=wavfile.read(k+'.raw.wav')[1].astype(float)/32768;M=np.vstack([M,np.zeros((sr*15,2))])[:15*sr];M/=np.abs(M).max()
    for t in(3,5,7,9,9.5,10,10.5,11.5): souffle(M,t,.11)
    M=np.stack([sosfilt(butter(2,35,'high',fs=sr,output='sos'),M[:,j]) for j in(0,1)],1);hf=np.stack([sosfilt(butter(1,900,"high",fs=sr,output="sos"),M[:,j]) for j in(0,1)],1);lf=np.stack([sosfilt(butter(1,170,"low",fs=sr,output="sos"),M[:,j]) for j in(0,1)],1);M=M+1.1*hf-.45*lf
    f=int(.45*sr);M[-f:]*=np.linspace(1,0,f)[:,None]**1.4;M/=np.abs(M).max()*1.05
    wavfile.write(k+'.wav',sr,(M*32767).astype(np.int16))
