import json,sys
from PIL import Image,ImageDraw,ImageFont
s=json.load(open('web/spec.json'))['shots']; ims=[]
for x in s:
    t=0.4 if x['id']=='cover' else (x['t0']+x['t1'])/2
    im=Image.open(f'out/snap/t{t:.2f}.jpg').resize((270,480)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,270,34],fill=(0,0,0)); d.text((6,6),f"{x['id']}  {x['t1']-x['t0']:.1f}s",fill='white',font=ImageFont.load_default(22)); ims.append(im)
W=Image.new('RGB',(270*7,960),'white')
for i,im in enumerate(ims): W.paste(im,((i%7)*270,(i//7)*480))
W.save(sys.argv[1] if len(sys.argv)>1 else 'out/pratinjau.jpg',quality=88)
