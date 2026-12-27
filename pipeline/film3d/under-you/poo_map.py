# The tight cut (user, 12-27: "hay pausas incomodas"). Film time -> cut time: dead air is cut out next to the picture cuts, or played faster where there is no cut.
import json
CUTS=[(2.05,2.35),(4.55,5.0),(6.55,7.2),(8.75,9.7),(13.5,14.2),(19.35,20.0),(23.8,24.4),(29.1,29.85),(32.05,32.6),(35.3,35.65),(38.15,39.1),(41.75,42.9),(47.0,47.2),(60.1,61.3)]
FAST=[(10.95,11.85,3.0),(15.5,16.65,1.5),(17.9,19.35,1.25),(33.75,35.2,1.5),(45.5,46.7,1.5),(54.9,55.9,2.0),(64.75,65.35,2.0)]
END=65.6;S=[];o=0;pts=sorted({0,END,*[x for c in CUTS for x in c],*[x for c in FAST for x in c[:2]]})
for a,b in zip(pts,pts[1:]):
    if any(c[0]<=a and b<=c[1] for c in CUTS):continue
    k=next((c[2] for c in FAST if c[0]<=a and b<=c[1]),1);S.append((a,b,k,round(o,4)));o+=(b-a)/k
DUR=round(int(o*30)/30,4)
def inv(t):
    for a,b,k,q in S:
        if t<a:return q
        if t<=b:return q+(t-a)/k
    return DUR+(t-END)
def src(t):
    for a,b,k,q in S:
        if t<q+(b-a)/k:return a+max(0,t-q)*k
    return END-.01
gone=lambda t:any(a<=t<b for a,b in CUTS)
if __name__=='__main__':json.dump({'S':S,'dur':DUR},open('poo/map.json','w'));print('cut length',DUR)
