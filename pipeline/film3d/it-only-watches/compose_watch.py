# 2D layer for "It Only Watches": hook text, captions, the NIGHT counter, the front-camera screen; then the grade. compose_watch.py <scene...> | still <img> <scene> <t> <out.png>
import sys, json, subprocess, os, math, random
import numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),".."),"/home/claude/nosleepstories/pipeline"]
from render import *
TL=json.load(open("timeline.json")); L=TL["lines"]; D=TL["scenes"]; st=lambda k:L[k][0]; en=lambda k:L[k][0]+L[k][1]
RED=(1,.27,.22); GOLD=(1,.82,.3); CUT=1.22; RV=2.86
def pop(t,t0): return 1+.14*max(0,1-(t-t0)/.14) if t>=t0 else 1
def big(ctx,txt,y,size,col=(1,1,1),a=1.0,p=1.0):
    if a<=0: return
    ctx.save(); ctx.select_font_face(SERIF,0,1); ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    if w>800: size*=800/w; ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    ctx.translate(W/2,y-size*.35); ctx.scale(p,p); ctx.move_to(-w/2,size*.35); ctx.text_path(txt); ctx.set_line_join(1); ctx.set_source_rgba(0,0,0,.88*a); ctx.set_line_width(17); ctx.stroke_preserve(); ctx.set_source_rgba(*col,a); ctx.fill(); ctx.restore()
def cap(ctx,k,text,t,y=1500,size=64,hold=.35,col=(1,1,1),end=None):
    """karaoke: the word being said is white, the ones before go grey"""
    t0=st(k)-.05; t1=(end if end is not None else en(k)+hold); a=min(clamp((t-t0)/.06),clamp((t1-t)/.10))
    if a<=0: return
    ctx.save(); ctx.select_font_face(SERIF,0,1); ctx.set_font_size(size); ls=wrap(ctx,text,800); words=text.split(); ln=[len(w)+1.5 for w in words]; tot=sum(ln); u=clamp((t-st(k)-.04)/max(.2,L[k][1]-.18))*tot; ac=0; cur=0
    for i,l in enumerate(ln):
        if u>=ac: cur=i
        ac+=l
    n=0; ctx.set_line_join(1)
    for i,l in enumerate(ls):
        x=W/2-ctx.text_extents(l)[4]/2; yy=y+(i-(len(ls)-1)/2)*size*1.25
        for w in l.split():
            if n<=cur:
                c=col if (n==cur or t>en(k)-.05) else tuple(.70*v+.02 for v in col)
                ctx.move_to(x,yy); ctx.text_path(w); ctx.set_source_rgba(0,0,0,.88*a); ctx.set_line_width(13); ctx.stroke_preserve(); ctx.set_source_rgba(*c,a); ctx.fill()
            x+=ctx.text_extents(w+" ")[4]; n+=1
    ctx.restore()
def tag(ctx,s,t): night(ctx,0,t,0,False,s)
def night(ctx,v,t,flip=-9,hot=False,s=None):
    s=s or f"NIGHT {v:,}"; k=max(0,1-(t-flip)/.16) if t>=flip else 0
    ctx.save(); ctx.select_font_face("DejaVu Sans",0,1); ctx.set_font_size(38); w=ctx.text_extents(s)[4]; ctx.translate(145+(w+44)/2,266); ctx.scale(1+.12*k,1+.12*k); ctx.set_source_rgba(0,0,0,.62); rrect(ctx,-(w+44)/2,-34,w+44,68,14); ctx.fill(); ctx.set_source_rgba(*(RED if hot else (1,1,1)),1); ctx.move_to(-w/2,14); ctx.show_text(s); ctx.restore()
def bracket(ctx,cx,cy,r,col,a,lw=5):
    if a<=0: return
    ctx.save(); ctx.set_source_rgba(*col,a); ctx.set_line_width(lw); q=r*.32
    for sx in (-1,1):
        for sy in (-1,1): ctx.move_to(cx+sx*r,cy+sy*(r-q)); ctx.line_to(cx+sx*r,cy+sy*r); ctx.line_to(cx+sx*(r-q),cy+sy*r); ctx.stroke()
    ctx.restore()
def camera_ui(ctx,t):
    m=clamp((t-RV)/.16); YOU=(312+63*m,1537-50*m,185); IT=(628+27*m,285+127*m,280)
    ctx.save(); ctx.set_source_rgba(0,0,0,.45); ctx.rectangle(0,1612,W,H-1612); ctx.fill()
    ctx.set_source_rgba(1,1,1,.95); ctx.set_line_width(8); ctx.arc(W/2,1735,64,0,7); ctx.stroke(); ctx.arc(W/2,1735,50,0,7); ctx.fill()
    ctx.select_font_face("DejaVu Sans",0,1); ctx.set_font_size(28)
    for x,s,c in ((W/2-190,"VIDEO",(1,1,1)),(W/2,"PHOTO",(1,.82,.2)),(W/2+200,"PORTRAIT",(1,1,1))): ctx.set_source_rgba(*c,.95); ctx.move_to(x-ctx.text_extents(s)[4]/2,1652); ctx.show_text(s)
    ctx.restore()
    j=lambda k:4*math.sin(t*k)
    a=clamp((t-1.62)/.08)*(1 if t>1.95 or int((t-1.62)*14)%2==0 else .35); bracket(ctx,YOU[0]+j(5),YOU[1]+j(4),YOU[2]*(1+.25*max(0,1-(t-1.62)/.2)),GOLD,a)
    if t>=2.28: b=1 if t>RV or int((t-2.28)*12)%2==0 else .25; bracket(ctx,IT[0]+j(4.4),IT[1]+j(5.2),IT[2]*(1+.30*max(0,1-(t-2.28)/.2)),RED if t>=RV else GOLD,b,6)
def O(s,ctx,t,f):
    if s=="s1":
        if t<1.32:
            big(ctx,"DON'T LOOK OUT",300,98); big(ctx,"YOUR WINDOW.",408,98)
            if t>=.72: big(ctx,"IT'S LOOKING IN.",1560,98,RED,p=pop(t,.72))
        else: big(ctx,"IT'S LOOKING IN.",290,98,RED,p=pop(t,1.32 if t<2.42 else 2.42))
    if s=="s2":
        k=0 if t<1.62 else 1 if t<2.86 else 2; night(ctx,k+1,t,(0,1.62,2.86)[k]); cap(ctx,"s2a","It tries to hide.",t,y=1560,hold=.25); cap(ctx,"s2b","It's not very good at it.",t,y=1560,size=60,hold=.3)
    if s=="s3": night(ctx,9,t,0); cap(ctx,"s3a","So you swung a bat.",t,y=1560)
    if s=="s4": night(ctx,31,t,0); cap(ctx,"s4a","You locked every door.",t,y=1560,hold=.3)
    if s=="s5": v=t>=1.93; night(ctx,215 if v else 214,t,1.93 if v else 0,v); cap(ctx,"s5a","You moved to another city.",t,y=560,hold=.2); cap(ctx,"s5b","It came with you.",t,y=1640,size=74,col=RED)
    if s=="s6":
        if t>=CUT: camera_ui(ctx,t)
        night(ctx,1000,t,0,t>=RV); cap(ctx,"s6a","Then one night, you opened your front camera.",t,y=1130 if t<CUT else 1010,size=56,end=RV-.12)
        if RV<=t<RV+.10: ctx.set_source_rgba(1,1,1,.85*(1-(t-RV)/.10)); ctx.paint()
    if s=="s7": night(ctx,1000,t,-9,True); cap(ctx,"s7a","Eight feet tall.",t,y=1560,hold=.2); cap(ctx,"s7b","Claws like kitchen knives.",t,y=1560,hold=.2); cap(ctx,"s7c","An inch from your neck.",t,y=1560,hold=.2)
    if s=="s8":
        k=min(6,int(clamp((t-.10)/2.35)*7)); N=(1,214,365,590,744,999,1000)[k]; (night(ctx,N,t,.10+k*2.35/7,k==6) if t<4.55 else None)
        cap(ctx,"s8a","It could have torn you apart a thousand times.",t,y=1570,size=56,hold=.2); cap(ctx,"s8b","It never does.",t,y=1560,hold=.25); cap(ctx,"s8c","It only watches.",t,y=300,size=88,col=RED,hold=.6)
    if s=="s9": tag(ctx,"40,000 YEARS AGO",t); cap(ctx,"s9a","It was the first thing ever born.",t,y=1560,hold=.2)
    if s=="sa": tag(ctx,"300 YEARS AGO",t); cap(ctx,"saa","It has watched everyone who ever lived.",t,y=1560,hold=.2)
    if s=="sb": tag(ctx,"TODAY",t); cap(ctx,"sba","All the way to the end.",t,y=1650,size=56,hold=.8)
    if s=="sc": cap(ctx,"sca","Then it turns to the next one.",t,y=1560,size=70,col=RED if t>1.1 else (1,1,1),hold=.9)
GR="eq=contrast=1.07:gamma=1.12:saturation=0.90,vignette=PI/6.6,noise=alls=5:allf=t"; GX={"s1":"gamma=1.24","s2":"gamma=1.16","s9":"gamma=1.12","sa":"gamma=1.18","sb":"gamma=1.06","sc":"gamma=1.06","s5":"gamma=1.22","s4":"gamma=1.18","s8":"gamma=1.14"}
def gr(s): return GR.replace("gamma=1.12",GX.get(s,"gamma=1.12"))
def run(s):
    n=int(round(D[s]*30)); dec=subprocess.Popen(["ffmpeg","-loglevel","error","-i",f"raw_{s}.mp4","-vf",gr(s),"-f","rawvideo","-pix_fmt","bgra","-"],stdout=subprocess.PIPE)
    enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",f"o_{s}.mp4"],stdin=subprocess.PIPE); last=bytearray(W*H*4)
    for f in range(n):
        b=dec.stdout.read(W*H*4)
        if len(b)==W*H*4: last=bytearray(b)
        buf=bytearray(last); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); O(s,cairo.Context(sf),f/30,f); sf.flush(); enc.stdin.write(bytes(buf))
    enc.stdin.close(); enc.wait(); print(s,n,flush=True)
def still(img,s,t,out):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",img,"-vf",gr(s).split(",noise")[0]+f",scale={W}:{H}","-f","rawvideo","-pix_fmt","bgra","st.raw"]); buf=bytearray(open("st.raw","rb").read()); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); O(s,cairo.Context(sf),t,int(t*30)); sf.write_to_png(out)
if __name__=="__main__":
    if sys.argv[1]=="still": still(sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5])
    else: [run(s) for s in sys.argv[1:]]
