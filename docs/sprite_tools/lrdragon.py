from PIL import Image
import numpy as np
d=Image.open('/tmp/dragon.png').crop((0,0,420,228));A=np.array(d);A[70:228,225:360,3]=0;A[150:228,215:420,3]=0;d=Image.fromarray(A)
sc=.5;d=d.resize((int(420*sc),int(228*sc)),Image.LANCZOS)
p='/home/user/-2026/assets/cards/frame/LR.png'
f=Image.open(p).convert('RGBA');f.alpha_composite(d,(1260-d.width-14,14));f.save(p)
b=Image.open('/home/user/-2026/docs/card_ref/template/card_base.png').convert('RGBA');b.alpha_composite(f)
b.crop((700,0,1260,420)).convert('RGB').save('/tmp/lrtop.png')
