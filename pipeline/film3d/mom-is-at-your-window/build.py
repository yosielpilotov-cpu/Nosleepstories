h=open('film/hst.html').read();A=h[:h.index('// ---------- materials and set')];q='(y<-.62?.05*open:0)';assert A.count(q)==1;A=A.replace(q,'.05*open*sm(-.50,-.80,y)');i=h.index('// lights\n');j=h.index('const TL=await fetch')
post=h[i:j].replace('normalBias=.008','normalBias=.02').replace('radius=5','radius=9').replace('texture2D(b,u).rgb*.55','mix(vec3(dot(texture2D(b,u).rgb,vec3(.33))),texture2D(b,u).rgb,.6)*.30').replace('DX,3.2,BZ-3','0,1,0')
open('film/win.html','w').write(A+open('film/win_set.js').read()+post+open('film/win_shots.js').read()+'\n</script>\n')
