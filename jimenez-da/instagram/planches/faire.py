# Vraies photos : on ne touche pas aux produits, on assombrit et rechauffe seulement le plan de travail autour.
import cv2,sys,numpy as np
P={'duo':[[(0,590),(130,440),(440,378),(880,345),(960,380),(1195,560),(1210,610),(1500,835),(1500,1290),(650,1604),(480,1600),(330,1530),(190,1440),(120,1400),(0,1410),(0,1080),(170,900),(160,840),(60,815),(0,780)]],
'charcuterie':[[(0,1030),(40,960),(150,830),(440,600),(690,370),(740,370),(1000,455),(1120,420),(1500,310),(1500,1600),(1400,1575),(1250,1555),(1000,1450),(900,1540),(780,1620),(640,1662),(400,1650),(330,1700),(60,1985),(0,2000)]],
'jambon':[[(0,100),(470,90),(460,250),(770,310),(1500,450),(1500,700),(1200,1300),(1100,1430),(850,1565),(500,1580),(380,1640),(100,1960),(0,1985),(0,1310),(90,1240),(30,1080),(0,990)]]}
C={'duo':(0,70),'charcuterie':(0,125),'jambon':(0,90)}
# la tranche de bois, sous la planche : on la remet dans l'ombre
B={'duo':[(1500,1198),(1300,1283),(1060,1376),(880,1440),(640,1508),(440,1522),(320,1508),(262,1450),(140,1345),(0,1305),(0,1700),(1500,1700)],
'charcuterie':[(1030,1330),(1005,1400),(950,1455),(860,1512),(740,1556),(600,1582),(400,1580),(330,1620),(200,1765),(60,1950),(0,2000),(800,2000),(1030,1480)],
'jambon':[(1330,1040),(1215,1225),(1040,1375),(900,1447),(480,1445),(370,1545),(150,1790),(0,1860),(0,2000),(1500,2000),(1500,800)]}
for i,n in enumerate(P,1):
    if len(sys.argv)>1 and sys.argv[1]!=n: continue
    a=cv2.imread(f'source/{n}.jpg');h,w=a.shape[:2];s=w/1500;m=np.zeros((h,w),np.uint8)
    for q in P[n]: cv2.fillPoly(m,[np.int32(np.array(q)*s)],255)
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r*s)+1,)*2)
    g=np.full((h,w),cv2.GC_PR_BGD,np.uint8);g[cv2.erode(m,k(22),borderValue=255)>0]=cv2.GC_FGD;g[(m>0)&(g!=1)]=cv2.GC_PR_FGD;g[cv2.dilate(m,k(22))==0]=cv2.GC_BGD
    cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    f=np.uint8((g==1)|(g==3))*255;f=cv2.morphologyEx(cv2.morphologyEx(f,cv2.MORPH_OPEN,k(7)),cv2.MORPH_CLOSE,k(9))
    f=np.uint8(cv2.GaussianBlur(f,(0,0),7*s)>127)*255
    flou=cv2.GaussianBlur(cv2.erode(f,k(9),borderValue=255),(0,0),8*s)
    f=cv2.GaussianBlur(f,(0,0),3.6*s)
    if n=='jambon': # l'arriere de la planche est flou : son bord doit l'etre aussi
        c=int(640*s);q=np.clip((c-np.arange(h))/(120*s),0,1)[:,None];f=np.uint8(f*(1-q)+flou*q)
    f=f.astype(np.float32)[...,None]/255
    x=(a/255.).astype(np.float32);y=x@np.array([.114,.587,.299],np.float32)
    # fond : meme photo, en brun sombre, la lumiere et les reflets restent
    t=np.clip(y,0,1)[...,None]**1.7;bg=t*np.array([.16,.25,.36],np.float32)+np.array([.03,.045,.075],np.float32)
    bg=cv2.GaussianBlur(bg,(0,0),2*s)
    fg=x*np.array([.93,.985,1.01],np.float32);l=fg.mean(2,keepdims=True);fg=l+(fg-l)*1.04;fg=np.clip(fg,0,1);fg=fg+.28*(fg*fg*(3-2*fg)-fg)
    e=np.zeros((h,w),np.uint8);cv2.fillPoly(e,[np.int32(np.array(B[n])*s)],255);e=cv2.GaussianBlur(e,(0,0),4*s).astype(np.float32)[...,None]/255*.8
    bois=np.clip(y,0,1)[...,None]**1.25*np.array([.22,.36,.56],np.float32)+np.array([.025,.04,.065],np.float32);fg=fg*(1-e)+bois*e
    o=fg*f+bg*(1-f);H=int(w*1.25);cy=int(C[n][1]*s);o=o[cy:cy+H]
    yy,xx=np.mgrid[0:H,0:w];v=1-.28*np.clip(np.hypot((xx-w/2)/(w*.62),(yy-H*.48)/(H*.62))-.55,0,1);o*=v[...,None].astype(np.float32)
    o=cv2.resize(np.clip(o,0,1),(1080,1350),interpolation=cv2.INTER_AREA);o=np.clip(o+.45*(o-cv2.GaussianBlur(o,(0,0),1)),0,1)
    cv2.imwrite(f'{i}.jpg',np.uint8(o*255+.5),[1,95])
