"""Comparison sheet with equal face width: clip above, old page, new page, column = same event.
python rows.py SPEC.json OUT.jpg
SPEC = {"cell":[420,420], "fw":220, "rows":[
  {"label":"clip K4x8 58.5","fw":205,"files":["a.png","b.png"],"at":[[960,410],[955,430]]},
  {"label":"before n19","fw":310,"files":[...],"at":[...]}, {"label":"after n20", ...}]}
fw of a row = face width at eye level in the pixels of ITS files; "at" = the point that goes to the middle of the cell
(between the eyes for a face, the collar for a body). One "at" for the whole row is allowed. Needs pillow."""
import json,sys
from PIL import Image,ImageDraw
if len(sys.argv)<3:sys.exit(__doc__)
S=json.load(open(sys.argv[1],encoding='utf-8'));cw,ch=S['cell'];n=max(len(r['files']) for r in S['rows'])
O=Image.new('RGB',(cw*n,(ch+22)*len(S['rows'])),'#1b1d22');D=ImageDraw.Draw(O)
for j,r in enumerate(S['rows']):
    k=S['fw']/r['fw'];y=j*(ch+22);note='' if k<=1.5 else f'   (enlarged {k:.1f}x: judge form, not edges)'
    D.text((6,y+5),f"{r['label']}   scale {k:.2f}{note}",fill='#ffd84a')
    at=r['at'] if isinstance(r['at'][0],list) else [r['at']]*len(r['files'])
    if len(at)!=len(r['files']):sys.exit(f"row {r['label']}: {len(r['files'])} files but {len(at)} points")
    for i,(f,(x,yy)) in enumerate(zip(r['files'],at)):
        I=Image.open(f).convert('RGB');w,h=cw/k,ch/k
        O.paste(I.transform((cw,ch),Image.EXTENT,(x-w/2,yy-h/2,x+w/2,yy+h/2),Image.BICUBIC,fillcolor=(27,29,34)),(i*cw,y+22))
if max(O.size)>2576:print(f'warning: {O.size[0]}x{O.size[1]} is scaled down when an agent looks at it (limit 2576 on the long side): fewer columns')
O.save(sys.argv[2],quality=93);print(sys.argv[2],O.size)
