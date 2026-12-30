# Cover for "Don't Blow Them Out". Run from pipeline/film3d/dont-blow-them-out (frame -1 of film.js is the cover drawing).
import subprocess
from PIL import Image,ImageEnhance
subprocess.run(['node','anim.mjs','stills','-1','cover'],check=True)
im=Image.open('cover/-1.jpg').convert('RGB')
ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.16)).enhance(1.08).save('../../../covers/dont-blow-them-out.jpg',quality=93)
