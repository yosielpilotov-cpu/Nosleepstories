S='/tmp/claude-0/s/175181972410/scratchpad/'
src=open(S+'cov/mk.py').read();src=src[:src.index('# A: the five')];exec(src)
def mk(p,s,y0,x0,rows,ty,out,vc,vr):
    global S
    i=Image.open(S+p).convert('RGB');z=(int(W*s),int(H*s));i=i.resize(z,Image.LANCZOS);c=Image.new('RGB',(W,H),(8,8,16));c.paste(i,(x0,y0))
    c=vig(c,.9,vc,vr,(6,4,12));c=ImageEnhance.Contrast(c).enhance(1.12);c=text(c,rows,ty);c.save(S+out,quality=93);return c
a=mk('co2/hi/h1@.3.jpg',1,0,0,[("THAT'S NOT",WH,170),("ITS FACE",YE,190)],1290,'co2/portada.jpg',(540,860),(700,980))
b=mk('win/hi/h1@.62.jpg',1.06,-112,-32,[("MOM IS AT",WH,180),("YOUR WINDOW",YE,176)],1290,'win/portada.jpg',(540,800),(760,980))
o=Image.new('RGB',(1720,960))
for k,c in enumerate((a,b)):o.paste(c.resize((540,960)),(k*860,0));o.paste(c.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS),(k*860+550,280))
o.save(S+'co2/covs.png')
