S='/tmp/claude-0/s/175181972410/scratchpad/'
src=open(S+'cov/mk.py').read();src=src[:src.index('# A: the five')].replace('cov/hi/','bur/hi/');exec(src)
c=place('cov_t0.jpg',1,0)
b=np.asarray(c).astype(float);d=np.asarray(vig(Image.fromarray((b*np.array([.55,.55,.92])).astype('uint8')),.85,(480,1130),(700,740))).astype(float)
R,G_,B_=b[...,0],b[...,1],b[...,2];yy,xx=np.mgrid[0:H,0:W]
# the two of him stay in daylight: soft light on each
def spot(x,y,rx,ry):return np.clip((1.15-np.hypot((xx-x)/rx,(yy-y)/ry))/.35,0,1)
m=np.maximum(spot(355,1420,330,400),spot(790,840,270,370));m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(26)))/255.
c=Image.fromarray(np.clip(d*(1-m[...,None])+b*1.03*m[...,None],0,255).astype('uint8'))
c=text(c,[("WHO DID",WH,180),("YOU BURY?",YE,180)],262);c.save(S+'bur/cover.png');c.save(S+'bur/portada.jpg',quality=93)
o=Image.new('RGB',(900,960));o.paste(c.resize((540,960)),(0,0));o.paste(c.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS),(570,280));o.save(S+'bur/cov_view.png')
