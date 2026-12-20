# Compose l'image du kit : les 9 pièces détourées, rangées à plat (fond 250,250,250).
import numpy as np, sys
from PIL import Image
A='/home/user/Jimy/scutify/pilates/shopify/assets/'
BG=(250,250,250)
def piece(f):
    im=Image.open(A+f).convert('RGB'); a=np.asarray(im).astype(int)
    m=np.abs(a-250).max(axis=2)>7; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def pose(can,im,box,f=1.0):
    x,y,w,h=box; s=min(w*f/im.width,h*f/im.height)
    im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    can.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
KITS={'beige':['tapis-beige','anneau-5lb-beige','barre-15kg-beige','poids-1kg-beige','bracelets-thelait'],
      'grisvert':['tapis-menthe','anneau-5lb-grisvert','barre-15kg-grisvert','poids-1kg-grisvert','bracelets-blanc']}
FIX=['vaure-photo-piece-cercle.webp','vaure-photo-piece-bandes.webp','vaure-photo-piece-brique.webp','vaure-photo-piece-ballon.webp']
for k,L in KITS.items():
    W,H=1600,1600; can=Image.new('RGB',(W,H),BG)
    t,an,ba,po,br=[piece(f'vaure-piece-{x}.webp') for x in L]
    ce,bd,bq,bl=[piece(f) for f in FIX]
    m=120; g=40; cw=(W-2*m-2*g)//3
    pose(can,t,(m,110,2*cw+g,400),.92)
    pose(can,an,(m+2*(cw+g),110,cw,400),.72)
    pose(can,ba,(m,560,W-2*m,190),.9)
    for i,im in enumerate([po,br,ce]): pose(can,im,(m+i*(cw+g),800,cw,330),.78)
    for i,im in enumerate([bd,bq,bl]): pose(can,im,(m+i*(cw+g),1170,cw,330),.74 if i!=2 else .6)
    can.save(A+f'vaure-kit-{k}.webp',quality=90)
    can.resize((800,800),Image.LANCZOS).save(f'/tmp/claude-0/s/659670272614/scratchpad/kit-{k}.png')
