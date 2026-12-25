import re,subprocess,numpy as np,random
t=open('/tmp/claude-0/s/235209592962/scratchpad/vid/flamenco.py').read()
exec(t[:t.index('A7=')])
A7='A A A Bb Bb Bb A A A A A A'.split()
# le soleil dort, puis s'ouvre
for k,m in enumerate([64,65,64]): P.n(L2,m,.05+k*.2,.5,62-k*4)
P.n(B_,33,.05,.6,70)
ras('A',.75,122,.5,3);ras('A',.75,100,.4,1,H);P.n(B_,33,.75,.5,116)
run([69,70,73,74,76,77,79,77,76],.95,v=94);ras('Bb',1.5,116,.3,2);P.n(B_,34,1.5,.4,112);run([74,73,70,69],1.6,v=96)
ras('Bb',2,116,.25,2);P.n(B_,34,2,.3,112);bat('Bb',2.125,80,True);bat('A',2.25,84);bat('A',2.375,84,True);ras('A',2.5,124,.42,4);P.n(B_,33,2.5,.4,118)
compas(3,'Dm Dm Dm C C C Bb Bb Bb A A A'.split(),112);run([62,64,65,67,69,70,73,74,76],3.35,v=98);run([77,76,74,73,74,76],4.25,v=104);run([79,77,76,74,76,72,74,70,69],4.75,v=102)
# la goutte : silence, elle tombe, puis l'arbre monte
ras('A',6,118,.2,2);P.n(B_,33,6,.3,112)
ras('Gm',6.6,122,.5,1);P.n(B_,31,6.6,.7,120)
run([55,58,62,67,70,74,58,62,67,70,74,79],6.8,.0833,88);run([57,62,65,69,74,77,81,77,74],7.8,.0833,98)
for b in range(4,12): 
    c='Gm' if b<8 else('Dm' if b<10 else 'A');tt=6+b*q;(ras if b in(6,8,10) else (lambda c,t,v,d,n:bat(c,t,v)))(c,tt,108 if b in(6,8,10) else 78,.26,2);bat(c,tt+q/2,74,True)
    if b in(6,8,10): P.n(B_,CH[c][0]-12 if c=='Gm' else CH[c][0]-(12 if c=='A' else 0),tt,.3,106)
run([81,79,77,76,74,73],8.5,v=104)
compas(9,'Dm Dm Dm C C C Bb Bb Bb A A A'.split(),116);run([74,77,81],9.35,v=106);run([79,77,76,77,79,81],9.75,v=104);run([79,77,76],10.5,v=104);run([74,72,70,74,77,74],11,v=104);run([76,73,70,69],11.5,v=106)
# la guitare : le grand moment
compas(12,A7,122);ras('A',12.75,116,.3,2,H);ras('A',13.5,116,.3,2,H);ras('A',14,116,.3,2,H);ras('A',14.5,122,.3,4,H)
run([81,82,81,79,77,79,77,76,74],12.8,v=110);run([76,77,76,74,73,74,73,70,69],13.55,v=110);run([73,76,79,82,81,79],14.05,v=112)
compas(15,'Bb Bb Bb C C C Bb Bb A A A A'.split(),114,(10,11));run([65,69,70,74,77,82],15.1,v=104);run([84,82,79,76,79,76,72],15.75,v=104);run([76,77],16.5,.12,108);run([82,81,79,77,76,74,73],16.85,v=106)
ras('A',17.5,126,1.8,4);ras('A',17.5,112,1.6,1,H);P.n(B_,33,17.5,1.8,122)
for k,m in enumerate([69,73,76,81]): P.n(L2,m,18.25+k*.125,1.2,84-k*3)
ras('A',19.25,78,1.2,1);P.n(B_,33,19.25,1.2,86)
P.save('m.mid',{G:(24,112,50,22),H:(24,78,92,26),B_:(32,78,64,8),L2:(24,121,72,30)})
subprocess.run(['fluidsynth','-ni','-q','-R','1','-C','0','-g','0.6','-r',str(sr),'-F','m.raw.wav',SF,'m.mid'],check=True,capture_output=True)
N=int(20.5*sr);M=wavfile.read('m.raw.wav')[1].astype(float)/32768;M=np.vstack([M,np.zeros((N,2))])[:N];M/=np.percentile(np.abs(M),99.9)
rng=np.random.default_rng(4);bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def add(x,t,g):
    i=int(t*sr);x=x[:N-i];M[i:i+len(x)]+=(x*g)[:,None]
u=np.arange(int(.12*sr))/sr
for i in range(16): # chaque chorizo : petit toc de bois
    f=rng.uniform(700,1100);add(np.sin(2*np.pi*f*u)*np.exp(-u*70),.8+i*.055,.10)
u=np.arange(int(.4*sr))/sr;add(np.sin(2*np.pi*(320*u+500*u*u))*np.exp(-u*16)+.4*np.sin(2*np.pi*75*u)*np.exp(-u*12),6.6,.4) # goutte
for tt in(9.35,10.42,10.62,10.92,11.12): souffle(M,tt,.16)
for i in range(11): add(bp(rng.normal(size=2400),1500,5000)*np.exp(-np.arange(2400)/260),15.05+i*.06,.14) # carreaux
souffle(M,16.3,.2)
n=int(1.1*sr);x=np.arange(n)/sr
for c in(0,1):
    ir=bp(rng.normal(size=n),250,5000)*np.exp(-x*6);ir/=np.sqrt((ir**2).sum());M[:,c]+=.16*fftconvolve(M[:,c],ir)[:N]
M=np.tanh(M*.95)*.9;f=int(.7*sr);M[-f:]*=(np.linspace(1,0,f)**1.4)[:,None]
wavfile.write('m.wav',sr,(M*32767/max(1,np.abs(M).max())).astype(np.int16))
