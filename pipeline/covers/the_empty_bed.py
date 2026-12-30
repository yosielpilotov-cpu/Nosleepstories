S='/tmp/claude-0/s/175181972410/scratchpad/'
src=open(S+'cov/mk.py').read();src=src[:src.index('# A: the five')].replace('cov/hi/','hst/hi/');exec(src)
c=place('op@.95.jpg',1,0)
a=np.asarray(c).astype(float);l=a.max(2,keepdims=True);c=Image.fromarray((a*np.clip((l-35)/70,.12,1)).astype('uint8'))
c=vig(c,.92,(540,900),(640,900),(6,4,12));c=ImageEnhance.Contrast(c).enhance(1.12)
c=text(c,[("DON'T OPEN",WH,170),("YOUR EYES",YE,176)],1235);c.save(S+'hst/cover.png');c.save(S+'hst/portada.jpg',quality=93)
o=Image.new('RGB',(900,960));o.paste(c.resize((540,960)),(0,0));o.paste(c.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS),(570,280));o.save(S+'hst/cov_view.png')
