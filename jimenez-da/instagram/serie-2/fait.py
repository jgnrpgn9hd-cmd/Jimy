# python3 fait.py : recadre en 1080x1350 sans jamais agrandir, pose le petit logo
import cv2,numpy as np,subprocess,os
H=os.path.dirname(os.path.abspath(__file__));N=H+'/../photos-nettes/';S='/tmp/claude-0/s/235209592962/scratchpad/'
L=H+'/../../shopify/theme-range/assets/'
js="""const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:290,height:80}});for(const n of['logo-clair','logo']){await p.setContent('<style>*{margin:0}img{width:270px;margin:8px}</style><img src="data:image/svg+xml;base64,'+fs.readFileSync(process.argv[1]+n+'.svg').toString('base64')+'">');await p.waitForTimeout(200);await p.screenshot({path:process.argv[2]+n+'.png',omitBackground:true})}await b.close()})()"""
subprocess.run(['node','-e',js,L,'/tmp/claude-0/s/235209592962/scratchpad/pub/'],check=True)
# nom, source, centre x, centre y, zoom de recadrage, logo, position
P=[('1-chorizo',N+'06-chorizo.jpg',.5,.5,1,'logo-clair','bg'),('2-bidon',S+'ph/olives.jpg',.5,.5,1,'logo','bd'),('3-jambon',N+'1-jambon.jpg',.45,.6,.8,'logo-clair','bg'),
('4-saucisson',N+'08-saucisson.jpg',.5,.5,1,'logo-clair','bd'),('5-huile',N+'3-huile.jpg',.5,.5,1,'logo','bd')]
for n,f,cx,cy,k,lo,po in P:
    a=cv2.imread(f);h,w=a.shape[:2];ch=int(min(h,w*1.25)*k);cw=int(ch*.8);assert cw>=1080,(n,cw)
    x=int(np.clip(w*cx-cw/2,0,w-cw));y=int(np.clip(h*cy-ch/2,0,h-ch));a=cv2.resize(a[y:y+ch,x:x+cw],(1080,1350),interpolation=cv2.INTER_AREA)
    g=cv2.imread(S+'pub/'+lo+'.png',-1).astype(float);gh,gw=g.shape[:2];X=52 if po=='bg' else 1080-gw-52;Y=1350-gh-44
    al=g[...,3:]/255;a[Y:Y+gh,X:X+gw]=a[Y:Y+gh,X:X+gw]*(1-al)+g[...,:3]*al;cv2.imwrite(f'{H}/{n}.png',a)
