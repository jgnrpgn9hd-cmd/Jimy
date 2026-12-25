# Gros plans plein cadre : recadrages reduits, jamais agrandis
from PIL import Image,ImageFilter,ImageDraw
S='/tmp/claude-0/s/235209592962/scratchpad/'
L={'a-saucisson':('vid/sau/big.jpg',(560,640,1080)),'b-chorizo':('vid/t/chorizo.jpg',(560,360,1085)),'c-olives':('ph/entree-olives.jpg',(0,120,1071)),
'd-huile':('ph/entree-huile.jpg',(560,60,1200)),'e-etal':('vid/t/etal.jpg',(300,500,1300)),'f-jambon':('vid/t/macro.jpg',(100,150,1500)),'g-jambon2':('vid/t/macro.jpg',(500,1000,1200)),'h-lame':('vid/t/lame.jpg',(700,500,1500)),'i-ceramique':('ph/ceramique.jpg',(0,350,1080)),'j-lomito':('pub/src/v-lomito-bellota.jpg',(200,0,960))}
o=Image.new('RGB',(5*510,2*640),'white');d=ImageDraw.Draw(o)
for i,(k,(f,(x,y,w))) in enumerate(L.items()):
    m=Image.open(S+f).convert('RGB');h=round(w*1.25);h=min(h,m.height-y);x=min(x,m.width-w)
    m=m.crop((x,y,x+w,y+h));m.save(S+f'pub/gp/{k}.png')
    o.paste(m.resize((500,round(500*h/w)),Image.LANCZOS),((i%5)*510,(i//5)*640));d.text(((i%5)*510+6,(i//5)*640+6),f'{k} {w}x{h}',fill='white')
o.save(S+'pub/gp/m.png')
