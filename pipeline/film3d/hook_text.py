# On-screen text for the 3D hook, drawn with the channel's lettering (cairo) on transparent PNGs.
import sys; sys.path.insert(0,'/home/claude/nosleepstories/pipeline')
from render import cairo, SERIF, W, H
def card(name, lines):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.select_font_face(SERIF,0,1)
    for txt,y,size,col in lines:
        c.set_font_size(size); w=c.text_extents(txt)[4]
        if w>930: size*=930/w; c.set_font_size(size); w=c.text_extents(txt)[4]
        x=W/2-w/2; c.move_to(x,y); c.text_path(txt); c.set_source_rgba(0,0,0,.85); c.set_line_width(16); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    s.write_to_png(name)
card('txt1.png',[("HIS BACK IS TO YOU.",960,88,(1,1,1))]); card('txt2.png',[("HIS BACK IS TO YOU.",960,88,(1,1,1)),("HIS FACE ISN'T.",1090,104,(1,.27,.22))]); card('txt3.png',[("AND THAT'S YOUR STOP.",345,82,(1,.27,.22))])
