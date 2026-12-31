"""Compare two pictures of the same moment tile by tile.
python tilediff.py BEFORE.png AFTER.png [OUT.png] [--tile 20] [--level 16] [--limit 5]
A share of the whole picture hides a small hole: a hole of 80 rig units changed 0.0097 % of the picture but 15 % of its worst
20 px tile (qa/retro/web/review-method.md). So this prints the worst tiles. Both pictures must come from the fixed start
(references/checks.md, section 3), otherwise tail, hair and springs differ by themselves.
A difference is a question ("was this meant?"), not a fault. Exit code 1 = at least one tile above the limit.
OUT.png = before, after, and after with the changed tiles boxed. Needs numpy and pillow (python)."""
import argparse,sys
import numpy as np
from PIL import Image,ImageDraw
sys.stdout.reconfigure(encoding='utf-8')
a=argparse.ArgumentParser();a.add_argument('before');a.add_argument('after');a.add_argument('out',nargs='?')
a.add_argument('--tile',type=int,default=20);a.add_argument('--level',type=int,default=16);a.add_argument('--limit',type=float,default=5)
q=a.parse_args()
A,B=[Image.open(f).convert('RGB') for f in (q.before,q.after)]
if A.size!=B.size:sys.exit(f'sizes differ: {A.size} {B.size}')
d=np.abs(np.asarray(A,np.int16)-np.asarray(B,np.int16)).max(2)>q.level
h,w=d.shape;t=q.tile;H,W=-(-h//t),-(-w//t)
p=np.zeros((H*t,W*t),bool);p[:h,:w]=d
n=p.reshape(H,t,W,t).mean((1,3))*100
print(f'whole picture {d.mean()*100:.4f} %, worst tile {n.max():.1f} %, tiles above {q.limit} %: {(n>q.limit).sum()}')
# join neighbouring tiles
hit=n>q.limit;seen=np.zeros_like(hit);box=[]
for y,x in zip(*np.nonzero(hit)):
    if seen[y,x]:continue
    st=[(y,x)];seen[y,x]=True;c=[]
    while st:
        i,j=st.pop();c.append((i,j))
        for k in range(max(0,i-1),min(H,i+2)):
            for l in range(max(0,j-1),min(W,j+2)):
                if hit[k,l] and not seen[k,l]:seen[k,l]=True;st.append((k,l))
    c=np.array(c);box.append((max(n[i,j] for i,j in c),c[:,1].min()*t,c[:,0].min()*t,min(w,(c[:,1].max()+1)*t),min(h,(c[:,0].max()+1)*t)))
for b in sorted(box,reverse=True)[:20]:print(f'  {b[0]:.0f} % at x {b[1]}-{b[3]} y {b[2]}-{b[4]}')
if q.out:
    M=B.copy();g=ImageDraw.Draw(M)
    for b in box:g.rectangle(b[1:],outline=(255,0,90),width=2)
    O=Image.new('RGB',(w*3,h))
    for i,I in enumerate((A,B,M)):O.paste(I,(i*w,0))
    O.save(q.out)
sys.exit(1 if box else 0)
