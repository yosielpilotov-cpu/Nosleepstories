# Puts the 2D layer (hook text, counter, captions, A/B tiles) over the rendered 3D scenes and grades them. compose.py <scene...> or 'still s9 1.2'
import sys, json, subprocess, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from render import *
from stops import counter_badge, ab_tiles
TL=json.load(open("timeline.json")); L=TL["lines"]; D=TL["scenes"]; st=lambda k:L[k][0]; en=lambda k:L[k][0]+L[k][1]
LATE=os.path.exists("take3.wav")   # the late voice lines; without them the captions follow the lines already recorded
RED=(1,.27,.22); AI=json.load(open("times.json")) if os.path.exists("times.json") else {}
def big(ctx, txt, y, size, col=(1,1,1), a=1.0, pop=1.0):
    if a<=0: return
    ctx.save(); ctx.select_font_face(SERIF,0,1); ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    if w>930: size*=930/w; ctx.set_font_size(size); w=ctx.text_extents(txt)[4]
    ctx.translate(W/2,y-size*.35); ctx.scale(pop,pop); ctx.move_to(-w/2,size*.35); ctx.text_path(txt); ctx.set_line_join(1); ctx.set_source_rgba(0,0,0,.85*a); ctx.set_line_width(16); ctx.stroke_preserve(); ctx.set_source_rgba(*col,a); ctx.fill(); ctx.restore()
def cap(ctx, k, text, t, y=1500, size=62, hold=.35, col=(1,1,1), italic=False):
    t0=st(k)-.08; a=min(clamp((t-t0)/.08),clamp((en(k)+hold-t)/.15))
    if a<=0: return
    ctx.save(); ctx.select_font_face(SERIF,2 if False else (1 if italic else 0),1); ctx.set_font_size(size); ls=wrap(ctx,text,880); n=len(text); shown=int(n*clamp((t-t0)/max(.3,L[k][1]*.88))); used=0; ctx.set_line_join(1)
    for i,ln in enumerate(ls):
        v=ln[:max(0,shown-used)]; used+=len(ln)+1
        if not v: continue
        ctx.move_to(W/2-ctx.text_extents(ln)[4]/2,y+(i-(len(ls)-1)/2)*size*1.28); ctx.text_path(v); ctx.set_source_rgba(0,0,0,.85*a); ctx.set_line_width(12); ctx.stroke_preserve(); ctx.set_source_rgba(*col,a); ctx.fill()
    ctx.restore()
pop=lambda t,t0:1+.12*max(0,1-(t-t0)/.14) if t>=t0 else 1
def O(s,ctx,t,f):
    B=lambda v,day,prev=None,tf=0,hot=False:counter_badge(ctx,t,"STOPS AWAY",v,prev=prev,t_flip=tf,day=day,hot=hot)
    if s=="s1":
        if t<2.7:
            big(ctx,"HIS BACK IS TO YOU.",960,88)
            if t>=1.5: big(ctx,"HIS FACE ISN'T.",1090,104,RED,pop=pop(t,1.5))
        elif t>=st("s1c")-.05: big(ctx,"HE'S AT YOUR STOP.",345,88,RED,pop=pop(t,st("s1c")-.05))
    if s=="s2": time_card(ctx,t,f,"FIVE DAYS EARLIER\u2026")
    if s=="s3": B(5,"MON 6:42 AM"); cap(ctx,"s3a","Monday. A man at a bus stop smiles at you.",t)
    if s=="s4": B(4,"TUE 6:42 AM",5,st("s4b")+.75); cap(ctx,"s4a","Tuesday. Same man. Same smile.",t,hold=0); cap(ctx,"s4b","One stop closer to your house.",t)
    if s=="s5": B(3,"WED 6:42 AM",4,.25); cap(ctx,"s5a","Wednesday. Closer.",t,hold=.1); cap(ctx,"s5b","He never gets on the bus.",t)
    if s=="s6": B(1,"THU 6:58 AM",3,.3,True); cap(ctx,"s6a","Thursday, you call the police.",t,hold=0); cap(ctx,"s6b","They find no one.",t)
    if s=="s7": cap(ctx,"s7a","But someone scratched a warning into the shelter.",t,y=1520,size=58,hold=.1); cap(ctx,"s7b","\u201cIf he reaches your stop, don't\u2026\u201d",t,y=1520,italic=True,col=RED,hold=.1); cap(ctx,"s7c","The last word is gone.",t,y=1520)
    if s=="s8": B(0,"FRI 6:42 AM",1,1.65,True); cap(ctx,"s8a","Friday. You open the curtains.",t,hold=.1); cap(ctx,"s8b","He's at your stop.",t,hold=0); cap(ctx,"s8c","His back is to you.",t,hold=.1); cap(ctx,"s8d","His face isn't.",t,size=76,col=RED,hold=.4)
    if s=="s9": B(0,"FRI 6:43 AM",hot=True); cap(ctx,"s9a","Your neighbor is walking straight at him." if LATE else "Your neighbor walks his dog right past him.",t,hold=0); cap(ctx,"s9b","He can't see him." if LATE else "He doesn't even look.",t,hold=.1); cap(ctx,"s9c","But the dog does.",t,col=RED)
    if s=="s11": cap(ctx,"s11a","The last word is on your window.",t,hold=.1); cap(ctx,"s11b","Smile.",t,size=92,col=RED,hold=.6)   # closed ending (standalone version)
    if s=="s12": cap(ctx,"s12a","You touch your face.",t,hold=.2); cap(ctx,"s12b","You already are.",t,size=76,col=RED,hold=.8)
    if s=="s13": B(5,"MON 6:42 AM",0,.35); cap(ctx,"s13a","Monday. Someone on a bus looks at you.",t,hold=.1); cap(ctx,"s13b","And you smile.",t,size=76,col=RED,hold=1.0)
    if s=="s10":
        c=st("s10d")-.08; big(ctx,"WHAT DO YOU DO?" if t<c else "COMMENT  A  OR  B",262,80,(1,1,1) if t<c else (1,.82,.3),a=clamp((t-st("s10a")+.08)/.08),pop=pop(t,c) if t>=c else pop(t,st("s10a")-.08))
        ab_tiles(ctx,t,st("s10b")-.15,"Run out. Warn your neighbor." if LATE else "Go out. Warn your neighbor.","Stay in. Call 911 again.",y0=1140,dy=185,t1=st("s10c")-.15,icons=("run","911"))
        a=ease((t-c)/.3)
        if a>0:
            ctx.save(); ctx.select_font_face(SERIF,0,1); ctx.set_font_size(34); x="Part 2 follows the most-voted choice."; ctx.set_source_rgba(0,0,0,.72*a); rrect(ctx,44,1505,ctx.text_extents(x)[4]+48,64,16); ctx.fill(); ctx.set_source_rgba(1,1,1,a); ctx.move_to(68,1548); ctx.show_text(x); ctx.restore()
GR="eq=contrast=1.08:gamma=1.16:saturation=0.95,vignette=PI/5.5,noise=alls=5:allf=t"
SRC=lambda s:{"s1":"raw.mp4"}.get(s,f"c_{s}.mp4")
def run(s):
    n=int(round(D[s]*30)); dec=None
    if s!="s2": dec=subprocess.Popen(["ffmpeg","-loglevel","error","-i",SRC(s),"-vf",GR.replace("gamma=1.16","gamma=1.42") if s=="s7" else GR,"-f","rawvideo","-pix_fmt","bgra","-"],stdout=subprocess.PIPE)
    enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",f"o_{s}.mp4"],stdin=subprocess.PIPE)
    last=bytearray(W*H*4)
    for f in range(n):
        if dec:
            b=dec.stdout.read(W*H*4)
            if len(b)==W*H*4: last=bytearray(b)
        buf=bytearray(last); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); c=cairo.Context(sf); O(s,c,f/30,f); sf.flush(); enc.stdin.write(bytes(buf))
    enc.stdin.close(); enc.wait(); print(s,n,flush=True)
def still(img,s,t,out):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",img,"-vf",GR.split(",noise")[0]+f",scale={W}:{H}","-f","rawvideo","-pix_fmt","bgra","st.raw"]); buf=bytearray(open("st.raw","rb").read()); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=buf,stride=W*4); O(s,cairo.Context(sf),t,3); sf.write_to_png(out)
if __name__=="__main__":
    if sys.argv[1]=="still": still(*[sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5]])
    else: [run(s) for s in sys.argv[1:]]
