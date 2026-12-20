"""Creates small/medium copies of every gallery image: gallery/thumbs (card strips) and gallery/mid (gallery carousel).
Run after adding screenshots:  python tools/make_thumbs.py"""
import os,glob
from PIL import Image
root=os.path.join(os.path.dirname(__file__),'..','public','assets','apps')
n=0
for g in glob.glob(os.path.join(root,'*','gallery')):
    for f in sorted(os.listdir(g)):
        p=os.path.join(g,f)
        if not os.path.isfile(p) or not f.endswith('.webp'): continue
        im=Image.open(p).convert('RGB')
        for sub,w,q in [('thumbs',220,72),('mid',560,80)]:
            d=os.path.join(g,sub); os.makedirs(d,exist_ok=True)
            h=round(im.height*w/im.width); im.resize((w,h),Image.LANCZOS).save(os.path.join(d,f),'WEBP',quality=q,method=6); n+=1
print('made',n,'files')
