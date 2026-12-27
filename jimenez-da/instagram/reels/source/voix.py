# python voix.py <dossier-voix> <mots.txt> <s|d> <sortie> : colle les phrases, cale chaque mot, ecrit voix.wav + tl.json
import sys,re,json,numpy as np,soundfile as sf
D,M,V,O=sys.argv[1:5];W={};cur=None
for l in open(M):
    l=l.strip()
    if l.startswith('cb/'): cur=l[3:-4];W[cur]=[]
    elif cur and '|' in l: W[cur]+=[(float(a),float(b),c.strip()) for a,b,c in re.findall(r'([\d.]+)-([\d.]+)(.*?) ?\|',l+'|')]
P=[('0','amis',['vos','amis','arrivent',None,'cinq','minutes'],.12),('1','ecoute',['alors','ecoutez','moi','bien'],.30),('2','jambon',['le1','jambon','planquez1',None,None],.22),
('b0','chorizo',['le2','chorizo','planquez2',None,None],.22),('b1','huile',['huile',None,'olive',None,'planquee',None],.35),('5','chips',['et','vous','sortez',None,'chips'],.45),
('6','anda',['ca','vient','andalousie',None,'etca',None,'ne',None,'partage','pas'],.35),('7','logo',['logo',None],.0)]
SR=24000;T=.06;out=[np.zeros(int(T*SR))];m={};s=[]
for f,sc,ks,pause in P:
    a,_=sf.read(f'{D}/{V}{f}.wav');w=W[V+f][:len(ks)];print(f,[x[2] for x in w])
    e=np.abs(a);d0=max(0,int((w[0][0])*SR));h=np.convolve(e,np.ones(480)/480,'same');on=np.argmax(h>.012);d0=max(0,on-600);fin=min(len(a),int((w[-1][1]+.16)*SR))
    x=a[d0:fin].copy();x[-1200:]*=np.linspace(1,0,1200);x[:240]*=np.linspace(0,1,240);x*=.09/np.sqrt((x**2).mean())
    if len(ks)>len(w): print('  !! mots manquants')
    for k,ww in zip(ks,w):
        if k: m[k]=round(T+max(0,ww[0]-d0/SR),3)
    s.append([sc,round(T,3) if s else 0]);out+=[x,np.zeros(int(pause*SR))];T+=len(x)/SR+pause
m['minutes']=m.get('minutes',m['cinq']+.3);s.insert(1,['cinq',float(m['cinq']-.03)]);i=[k for k,_ in s].index('anda');s.insert(i+1,['partage',float(m['etca']-.03)])
b=[k for k,_ in s].index('logo');L=s[b][1];m['logo']=L;m['sous']=L+.55;m['site']=L+.85;fin=round(L+2.7,2)
y=np.concatenate(out);y=np.pad(y,(0,max(0,int(fin*SR)-len(y))))[:int(fin*SR)]
# petit choc sourd quand le volet se ferme
n=int(.22*SR);tt=np.arange(n)/SR;toc=.22*np.sin(2*np.pi*(62*tt+18*(1-np.exp(-tt*30))/3))*np.exp(-tt*22)
for k in('planquez1','planquez2','planquee'):
    q=int(m[k]*SR);y[q:q+n]+=toc
sf.write(f'{O}/voix.wav',y,SR);json.dump(dict(fin=fin,m=m,s=s),open(f'{O}/tl.json','w'),indent=1);print(fin,s)
