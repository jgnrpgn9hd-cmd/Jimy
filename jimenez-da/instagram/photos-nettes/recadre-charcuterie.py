from PIL import Image
S='/tmp/claude-0/s/235209592962/scratchpad/px2/g/';D='/home/user/Jimy/jimenez-da/instagram/photos-nettes/'
for n,f,cx,cy in [('06-chorizo','9287523',.5,.9),('07-tranches','u1460122109654',.5,.5),('08-saucisson','4639731',.5,.45),('09-planche','u1695606392727',.5,.5),('10-aperitif','u1773754109448',.5,.6)]:
    m=Image.open(S+f+'.jpg').convert('RGB');W,H=m.size;w=int(min(W,H*.8));h=int(w*1.25);x=int((W-w)*cx);y=int((H-h)*cy)
    m=m.crop((x,y,x+w,y+h)).resize((2160,2700),Image.LANCZOS);m.save(D+n+'.jpg',quality=94,subsampling=0);print(n,w)
