# 2D layer for "The Doorbell Clip" in 3D: doorbell-camera HUD, hook text, signal tears, captions. compose_db.py <scene...> | still <img> <scene> <t> <out.png>
import sys, json, subprocess, os, math, random
import numpy as np
P="/home/claude/nosleepstories/pipeline"
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),".."),P]
from render import *
TL=json.load(open("timeline.json")); L=TL["lines"]; D=TL["scenes"]; st=lambda k:L[k][0]; en=lambda k:L[k][0]+L[k][1]
RED=(1,.27,.22); BEATS=(0,.75,1.5)
def pop(t,t0): return 1+.14*max(0,1-(t-t0)/.14) if t>=t0 else 1
def big(ctx,txt,y,size,col=(1,1,1),a=1.0,p=1.0,slant=0):
    if a<=0: return
    ctx.save(); ctx.select_font_face(SERIF,slant,1); ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    if w>800: size*=800/w; ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    ctx.translate(W/2,y-size*.35); ctx.scale(p,p); ctx.move_to(-w/2,size*.35); ctx.text_path(txt); ctx.set_line_join(1); ctx.set_source_rgba(0,0,0,.88*a); ctx.set_line_width(17); ctx.stroke_preserve(); ctx.set_source_rgba(*col,a); ctx.fill(); ctx.restore()
def hud(ctx,t,clock,live=True):
    ctx.save(); ctx.select_font_face("DejaVu Sans",0,1); ctx.set_font_size(32)
    def put(x,y,s,a=.92):
        ctx.set_source_rgba(0,0,0,.55); ctx.move_to(x+2,y+2); ctx.show_text(s); ctx.set_source_rgba(1,1,1,a); ctx.move_to(x,y); ctx.show_text(s)
    if live:
        ctx.set_source_rgba(.92,.12,.10,.6+.4*(math.sin(t*6)>-.3)); rrect(ctx,145,236,104,46,10); ctx.fill(); ctx.set_source_rgba(1,1,1,1); ctx.set_font_size(28); ctx.move_to(164,269); ctx.show_text("LIVE"); ctx.set_font_size(32); put(268,270,"Front Door")
    else: put(145,270,"\u25c0\u25c0 REW")
    ctx.select_font_face(MONO,0,1); ctx.set_font_size(32); put(935-ctx.text_extents(clock)[4],270,clock); ctx.restore()
def tear(a,f,k):
    """Signal tear: horizontal slices of the frame slide sideways, with a little colour split."""
    if k<=0: return a
    q=random.Random(f*13+5); o=a.copy()
    for _ in range(int(4+12*k)):
        y=q.randrange(0,H-140); h=q.randrange(12,130); dx=int(q.uniform(-120,120)*k); o[y:y+h]=np.roll(o[y:y+h],dx,axis=1)
    s=int(10*k)
    if s: o[:,:,2]=np.roll(o[:,:,2],s,axis=1); o[:,:,0]=np.roll(o[:,:,0],-s,axis=1)
    if q.random()<.6*k: o[:,:,:3]=np.clip(o[:,:,:3].astype(np.int16)+int(38*k),0,255)
    return o
def warp(s,t):
    if s=="s1":
        b=[x for x in BEATS if t>=x][-1]; j=max(0,1-(t-b)/.17) if b>0 or t<.1 else 0
        g=st("s1b")+.05; return max(j*(.45 if b==0 else 1),max(0,1-(t-g)/.13) if t>=g else 0)
    if s=="s2": return .55 if t<D["s2"]-.12 else 1
    return 0
def O(s,ctx,t,f):
    if s=="s1":
        hud(ctx,t,"04:11:%02d"%(3+int(t)))
        big(ctx,"IT HAS YOUR FACE.",400,92,p=pop(t,0) if t>.0 else 1)
        if t>=BEATS[2]: big(ctx,"\u201cTHE ONE INSIDE",1400,84,RED,p=pop(t,1.5)); big(ctx,"ISN'T ME.\u201d",1505,96,RED,p=pop(t,1.5))
    if s=="s2":
        p=clamp(t/D["s2"]); m=int(71-69*p); hud(ctx,t,"%02d:%02d:%02d"%(3+m//60,m%60,59-int(p*400)%60),False)
        q=random.Random(f)
        for _ in range(9): ctx.set_source_rgba(.85,.9,.95,q.uniform(.04,.16)); ctx.rectangle(0,q.uniform(0,H),W,q.uniform(2,9)); ctx.fill()
        big(ctx,"ONE HOUR EARLIER\u2026",1430,88)
GR="lenscorrection=k1=-0.06:k2=-0.03:i=bilinear,eq=contrast=1.06:gamma=1.30:saturation=0.95,vignette=PI/6,noise=alls=7:allf=t"
def run(s):
    n=int(round(D[s]*30)); dec=subprocess.Popen(["ffmpeg","-loglevel","error","-i",f"raw_{s}.mp4","-vf",GR,"-f","rawvideo","-pix_fmt","bgra","-"],stdout=subprocess.PIPE)
    enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",f"o_{s}.mp4"],stdin=subprocess.PIPE)
    last=None
    for f in range(n):
        b=dec.stdout.read(W*H*4)
        if len(b)==W*H*4: last=b
        a=tear(np.frombuffer(last,np.uint8).reshape(H,W,4).copy(),f,warp(s,f/30)); buf=bytearray(a.tobytes()); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); O(s,cairo.Context(sf),f/30,f); sf.flush(); enc.stdin.write(bytes(buf))
    enc.stdin.close(); enc.wait(); print(s,n,flush=True)
def still(img,s,t,out):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",img,"-vf",GR.split(",noise")[0]+f",scale={W}:{H}","-f","rawvideo","-pix_fmt","bgra","st.raw"]); a=tear(np.fromfile("st.raw",np.uint8).reshape(H,W,4).copy(),int(t*30),warp(s,t)); buf=bytearray(a.tobytes()); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); O(s,cairo.Context(sf),t,int(t*30)); sf.write_to_png(out)
if __name__=="__main__":
    if sys.argv[1]=="still": still(sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5])
    else: [run(s) for s in sys.argv[1:]]
