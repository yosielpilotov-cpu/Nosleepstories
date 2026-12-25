# is every line still understandable? STOI against the clean voice (1 = perfect) and what a plain speech recognizer hears, old mix and new
import sys,json,numpy as np,soundfile as sf;sys.path.insert(0,'house/pylib')
from pystoi import stoi
from scipy.signal import resample_poly,welch
from pocketsphinx import Decoder
from concurrent.futures import ProcessPoolExecutor
SR=48000;TL=json.load(open('house/timeline.json'))['lines'];c,_=sf.read('house/v_clean.wav');old,_=sf.read('house/master_used.wav');new,_=sf.read('house/master.wav');mic,_=sf.read('house/v_mic.wav');old=old.mean(1);new=new.mean(1)
def one(k):
    l=TL[k];i,j=int((l['s']-.12)*SR),int((l['e']+.12)*SR);i=max(i,0);r=[]
    for x in(old,new):
        s=x[i:j];y=resample_poly(s,1,3);y=np.pad(y/np.abs(y).max()*.6,4000);D=Decoder(loglevel='FATAL');D.start_utt();D.process_raw((y*32767).astype(np.int16).tobytes(),full_utt=True);D.end_utt();h=D.hyp();r+=[stoi(c[i:j],s,SR),h.hypstr if h else '-']
    f,p=welch(mic[i:j],SR,nperseg=4096);P=p.sum();q=np.cumsum(p)/P;return k,r,[int(f[np.searchsorted(q,v)]) for v in(.02,.5,.98)]
if __name__=='__main__':
    print('line  STOI old->new  band that holds the voice (2%, middle, 98%)   heard')
    with ProcessPoolExecutor(4) as ex:
        for k,r,b in ex.map(one,TL):print(f"{k:4} {r[0]:.2f} -> {r[2]:.2f}  {b}  real: {' '.join(w[0] for w in TL[k]['w'])}  | old: {r[1]} | new: {r[3]}")
