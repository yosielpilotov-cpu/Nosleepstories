// ---------- thumbnails (negative t) and the cover
function big(c,a,y,z,col){c.save();let s=z;c.font=`${z}px Titan`;word(c,a,540,y,s,col,1,0);c.restore();}
function thumb(c,k){reset(c);const T=.01,x=540;c.fillStyle='#03100e';c.fillRect(0,0,W,H);bgd(c,B.room[2],0,0,1.4,.45);
 const bust=(fx,fy,s,r,f,o={})=>{BH(c,540,1500,1300,.55);const l=layer(l=>{body(l,fx,fy,s,r);at(l,fx,fy,s,r,()=>face(l,{t:3.03,li:.5,...f}));});lit(l,540,1500,2300,{h:0,b:1,s:0},.16);tex(l,fx,fy,s,.5);reset(c);inkstamp(c,10);};
 if(k==1){bust(540,1120,1.52,.07,{wide:1,mo:0,eyes:{}});words(c,[['ELEVEN EYES',505,165,YE]]);}
 if(k==2){bust(560,1010,1.95,-.08,{wide:1,mo:0,hole:1.1});words(c,[['ONE IS',1385,150,WH],['FOR YOU',1385+150,0,WH]].slice(0,0));words(c,[['ONE IS FOR YOU',500,138,'#ff4a3c']]);}
 if(k==3){bust(540,1010,1.30,.05,{wide:1,mo:.9,hole:1});const g=layer(l=>{keyHand(l,190,1130,1.02,-1,0,{});keyHand(l,890,1130,1.02,1,0,{});});lit(g,540,1500,2200,{h:0,b:1,s:0},.1);reset(c);inkstamp(c,8);words(c,[['IT LIES',505,200,'#ff4a3c']]);}
 if(k==4){bust(540,960,1.42,.06,{wide:1,mo:0,hole:1});const g=layer(l=>{keyHand(l,180,1150,.98,-1,0,{});keyHand(l,900,1150,.98,1,0,{});});lit(g,540,1500,2200,{h:0,b:1,s:0},.1);reset(c);inkstamp(c,8);words(c,[['ELEVEN EYES',365,165,YE],['PART 1',1600,120,WH]]);}
 reset(c);const g=c.createRadialGradient(540,1000,500,540,1000,1150);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,6,6,.5)');c.globalCompositeOperation='multiply';c.fillStyle=g;c.fillRect(0,0,W,H);reset(c);}
function words(c,L){for(const [a,y,z,col] of L)word(c,a,540,y,z,col,1,0);}
