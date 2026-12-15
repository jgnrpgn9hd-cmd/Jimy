import numpy as np
from PIL import Image, ImageFilter, ImageDraw
COL={'beige':(222,212,194),'blanc':(236,234,229),'menthe':(170,206,196)}
S=2;C=1600*S
def render(rgb):
    base=np.array(rgb,float)/255
    H=W=C
    img=np.ones((H,W,3))*250/255
    yy,xx=np.mgrid[0:H,0:W]
    R=120*S; L=1000*S; cx=W//2-30*S; cy=H//2-150*S
    x0=cx-L//2; x1=cx+L//2; ex=R*0.38
    # flat tail toward the viewer: from roll bottom (cy+R) down to cy+R+T, skewed slightly
    T=300*S; th=10*S; sk=0.0
    ty0=cy+R*0.55; ty1=cy+R+T
    def tx(y): return (y-ty0)*sk
    wd=lambda y: np.clip((y-ty0)/(ty1-ty0),0,1)*70*S
    inT=(yy>=ty0)&(yy<=ty1)&(xx>=x0-wd(yy))&(xx<=x1+wd(yy))
    # shadow under everything
    m=np.zeros((H,W),bool)
    m|=(yy>=ty0)&(yy<=ty1+th)&(xx>=x0-wd(yy)-6*S)&(xx<=x1+wd(yy)+6*S)
    m|=(np.abs(yy-(cy+R*0.9))<R*0.25)&(xx>x0-ex)&(xx<x1+ex)
    shm=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28*S)))/255
    img=img*(1-0.16*shm[...,None])
    # thickness edge (front & right)
    edge=(yy>ty1)&(yy<=ty1+th)&(xx>=x0-wd(ty1))&(xx<=x1+wd(ty1))
    img=np.where(edge[...,None],base*0.72,img)
    # tail surface: matte, slight gradient (darker near roll), fine texture
    g=(yy-ty0)/(ty1-ty0)
    tail=base*(0.93+0.07*np.clip(g,0,1))[...,None]
    rng=np.random.default_rng(1); noise=rng.normal(0,0.012,(H,W))
    tail=tail*(1+noise)[...,None]
    img=np.where(inT[...,None],tail,img)
    # roll body (matte)
    body=((xx>=x0)&(xx<=x1)&(np.abs(yy-cy)<=R))|((((xx-x0)/ex)**2+((yy-cy)/R)**2)<=1)
    t=np.clip((yy-cy)/R,-1,1); nz=np.sqrt(1-t**2)
    lam=0.62+0.38*(nz*0.8-t*0.45)
    sh=np.clip(lam,0,1.05)[...,None]*base*(1+noise*0.8)[...,None]
    img=np.where(body[...,None],sh,img)
    # right end ellipse with spiral
    rc=((xx-x1)/ex)**2+((yy-cy)/R)**2; end=rc<=1
    endc=base*0.92
    img=np.where(end[...,None],endc*(1+noise*0.5)[...,None],img)
    out=Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8))
    d=ImageDraw.Draw(out)
    dark=tuple(int(v*255*0.66) for v in base)
    n=11; pts=[]
    for i in range(0,n*360+1,2):
        a=np.radians(i); r=0.14+0.86*(i/(n*360))
        pts.append((x1+ex*r*np.cos(a), cy+R*r*np.sin(a)))
    d.line(pts,fill=dark,width=int(2.2*S))
    d.ellipse([x1-ex*0.13,cy-R*0.13,x1+ex*0.13,cy+R*0.13],fill=tuple(int(v*255*0.5) for v in base))
    out=out.resize((1600,1600),Image.LANCZOS)
    # recentre on content
    a=np.asarray(out).astype(int); fg=np.abs(a-250).max(axis=2)>6
    ys,xs=np.where(fg); bx=(xs.min()+xs.max())//2; by=(ys.min()+ys.max())//2
    can=Image.new('RGB',(1600,1600),(250,250,250)); can.paste(out,(800-bx,800-by))
    return can
for k,v in COL.items():
    im=render(v); im.save(f'roll-{k}.png')
