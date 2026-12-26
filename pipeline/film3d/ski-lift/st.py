import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'house/pylib');from pystoi import stoi
SR=48000;L=json.load(open('lift/timeline.json'))['lines'];c,_=sf.read('lift/v_clean.wav');m,_=sf.read('lift/master.wav');m=m.mean(1)
for k,l in L.items():
    i,j=int(l['s']*SR),int(l['e']*SR);p=int(.1*SR);x,y=c[max(0,i-p):j+p],m[max(0,i-p):j+p]
    if len(x)<.9*SR:x,y=np.tile(x,2),np.tile(y,2)
    print(k,round(float(stoi(x,y,SR)),2),end=' | ')
