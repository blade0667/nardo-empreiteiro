import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','logo'))
import brand
d=os.path.dirname(os.path.abspath(__file__))
h=open(os.path.join(d,'src.html'),encoding='utf-8').read()
h=h.replace('{{DEFS}}',brand.defs()).replace('{{HERO}}',brand.hero()).replace('{{FAVICON}}',brand.favicon())
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(h); print('site ok',len(h))
