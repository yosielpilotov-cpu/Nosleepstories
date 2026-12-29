import re
S='/tmp/claude-0/s/175181972410/scratchpad/'
src=open(S+'cov/mk.py').read();src=src[:src.index('# A: the five')].replace('cov/hi/','cut/hi/');exec(src)
s=1.38;X,Y=462,790;x0=int(540-X*s);y0=int(925-Y*s)
c=place('cov_t1.05.jpg',s,y0,min(0,x0));base=np.asarray(c).astype(float)
red=((base[...,0]>190)&(base[...,1]<40)&(base[...,2]<40));red=np.asarray(Image.fromarray((red*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)))/255.
d=vig(Image.fromarray((base*np.array([.66,.62,.98])).astype('uint8')),.88,(540,1010),(700,760));d=np.asarray(d)*(1-red[...,None])+base*red[...,None]
c=Image.fromarray(d.astype('uint8'));f=lambda x,y:(int(min(0,x0)+x*s),int(y0+y*s))
e=np.zeros((H,W));yy,xx=np.mgrid[0:H,0:W]
for (ex,ey) in (f(394,769),f(510,757)):e=np.maximum(e,np.clip(46-np.hypot(xx-ex,yy-ey),0,3)/3)
e=e[...,None];c=Image.fromarray((np.asarray(c)*(1-e)+np.clip(base*1.08,0,255)*e).astype('uint8'))
k=ImageDraw.Draw(c)
def band(P,w,col):
    for x,y in P:k.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=col)
q=lambda p0,p1,p2:[((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,160)]
A=q((772,1322),(835,1352),(872,1272));B=q((842,1318),(880,1390),(872,1480))
for w,col in((58,(24,10,36)),(42,(238,10,16))):band(A,w,col);band(B if w<50 else B[:118],w,col)
c=glow(c,[f(394,769),f(510,757)],44,k=.8)
c=text(c,[("YOU'RE",WH,215),("THE DOG.",YE,215)],262);c.save(S+'cut/cover.png');c.save(S+'cut/portada.jpg',quality=93)
o=Image.new('RGB',(900,960));o.paste(c.resize((540,960)),(0,0));o.paste(c.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS),(570,280));o.save(S+'cut/cov_view.png')
