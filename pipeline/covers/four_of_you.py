import sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
import numpy as np
S='/tmp/claude-0/s/175181972410/scratchpad/';FONT=sys.argv[1];W,H=1080,1920
def place(p,s,y0,x0=0):
    i=Image.open(S+'cov/hi/'+p).convert('RGB');i=i.resize((int(W*s),int(H*s)),Image.LANCZOS);o=Image.new('RGB',(W,H),i.getpixel((W//2,3)))
    o.paste(i,(x0,y0))
    if y0>0:o.paste(i.crop((0,0,i.width,y0)).transpose(Image.FLIP_TOP_BOTTOM),(x0,0))
    return o
def vig(o,a=.75,c=(540,1000),r=(760,900),col=(8,5,24)):
    y,x=np.mgrid[0:H,0:W];d=np.clip(np.hypot((x-c[0])/r[0],(y-c[1])/r[1])-.55,0,1)*a*1.6;d=np.clip(d,0,a)[...,None]
    return Image.fromarray((np.asarray(o)*(1-d)+np.array(col)*d).astype('uint8'))
def glow(o,pts,r,col=(255,236,120),k=1.0):
    g=Image.new('RGB',(W,H));d=ImageDraw.Draw(g)
    for x,y in pts:d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    a=g.filter(ImageFilter.GaussianBlur(r*1.2));b=g.filter(ImageFilter.GaussianBlur(r*3))
    return ImageChops.screen(ImageChops.screen(o,a),ImageEnhance.Brightness(b).enhance(k))
def text(o,rows,y,maxw=960):
    d=ImageDraw.Draw(o)
    for s,col,z in rows:
        f=ImageFont.truetype(FONT,z)
        while d.textlength(s,font=f)>maxw:z-=4;f=ImageFont.truetype(FONT,z)
        sw=int(z*.13);d.text((W/2+6,y+10),s,font=f,fill=(10,6,28),anchor='mt',stroke_width=sw,stroke_fill=(10,6,28));d.text((W/2,y),s,font=f,fill=col,anchor='mt',stroke_width=sw,stroke_fill=(18,10,40));y+=int(z*1.02)
    return o
WH,YE,RD=(255,253,242),(255,214,40),(255,60,60)
# A: the five, bright
a=vig(place('still_t4.6.jpg',1.14,70,-75),.8,(540,1010));a=text(a,[("4 GOT IN.",WH,190),("NOW WE'RE 5.",YE,190)],285);a.save(S+'cov/A.png')
# B: the mirror eyes, huge
s=2.45;b=place('pov_t34.2.jpg',s,int(900-411*2.16*s),int(540-295*2.16*s));b=vig(b,.6,(540,900));b=glow(b,[(540-45.5*2.16*s,900),(540+45.5*2.16*s,900)],110,k=.9);b=text(b,[("4 GOT IN.",WH,190)],330);b=text(b,[("WHO'S THE 5TH?",YE,190)],1290);b.save(S+'cov/B.png')
# C: the five in the dark, watched from the mirror
c=place('still_t3.3.jpg',1.14,400,-75);c=Image.fromarray((np.asarray(c)*np.array([.74,.70,.95])).astype('uint8'));c=vig(c,.8,(540,1230),(760,800))
m=Image.open(S+'cov/hi/pov_t34.2.jpg').convert('RGB').crop((int(150*4.32),int(357*4.32),int(440*4.32),int(466*4.32))).resize((840,316),Image.LANCZOS);k=Image.new('L',(840,316),0);ImageDraw.Draw(k).rounded_rectangle((0,0,839,315),60,fill=255)
fr=Image.new('RGBA',(880,356),(0,0,0,0));ImageDraw.Draw(fr).rounded_rectangle((0,0,879,355),78,fill=(8,5,20,255),outline=(96,84,150,255),width=9);fr.paste(m,(20,20),k);fr=fr.rotate(-3,expand=True,resample=Image.BICUBIC);c.paste(fr,(540-fr.width//2,665),fr);c=glow(c,[(540-122,665+fr.height//2-6),(540+142,665+fr.height//2+9)],62,k=.8)
c=text(c,[("WHO'S",WH,205),("THE 5TH?",YE,205)],262);c.save(S+'cov/C.png')
o=Image.new('RGB',(3*560+3*290+60,1000),(24,24,28))
for i,n in enumerate((a,b,c)):o.paste(n.resize((540,960),Image.LANCZOS),(10+i*560,20))
for i,n in enumerate((a,b,c)):g=n.crop((0,240,1080,1680)).resize((270,360),Image.LANCZOS);o.paste(g,(1710+i*285,300))
o.save(S+'cov/abc.png')
