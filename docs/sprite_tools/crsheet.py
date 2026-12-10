from PIL import Image,ImageDraw,ImageFont
F=['ヤマメ','イワナ','カジカ','アユ','オイカワ','ウグイ','ニゴイ','コイ','フナ','ナマズ','ウナギ','オオウナギ','ふちのぬし','タナゴ','ドジョウ','カワムツ','ギギ','ブラックバス','ニジマス','サクラマス','ライギョ','アマゴ','イトウ']
U={'ヤマメ':'イワメ','イワナ':'ゴギ','カジカ':'こはくカジカ','アユ':'リュウキュウアユ','オイカワ':'べにオイカワ','ウグイ':'アカハラ','ニゴイ':'コウライニゴイ','コイ':'ヒゴイ','フナ':'ヒブナ','ナマズ':'きいろナマズ','ウナギ':'きいろウナギ','オオウナギ':'しろオオウナギ','タナゴ':'ほしぞらタナゴ','ドジョウ':'ヒドジョウ','カワムツ':'にじいろカワムツ','ギギ':'まっくろギギ','ブラックバス':'フロリダバス','ニジマス':'ホウライマス','サクラマス':'さくらふぶき サクラマス','ライギョ':'しろライギョ','アマゴ':'サツキマス','イトウ':'べにイトウ'}
font=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',26);tf=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',34)
CW,CH=360,500;LH=70;G=24
def sheet(items,title,out,cols=4):
  rows=(len(items)+cols-1)//cols;W=cols*CW+(cols+1)*G;H=80+rows*(CH+LH+G)+G
  o=Image.new('RGB',(W,H),'#f4efe4');d=ImageDraw.Draw(o);d.text((G,24),title,fill='#3a2a18',font=tf)
  for k,(fn,lab,fname) in enumerate(items):
    r,c=divmod(k,cols);x=G+c*(CW+G);y=80+r*(CH+LH+G)
    im=Image.open('/home/user/t/cr/'+fn).convert('RGB');im.thumbnail((CW,CH));o.paste(im,(x+(CW-im.width)//2,y))
    d.text((x,y+CH+10),lab,fill='#3a2a18',font=font);d.text((x,y+CH+40),fname,fill='#7a6040',font=font)
  o.save(out);print(out,o.size)
nrm=[(f'{i+1:02d}.png',f'No.{i+1:02d} {n}',f'front/{i+1:02d}.png') for i,n in enumerate(F)]
uq=[(f'{i+1:02d}_u.png',f'No.{i+1:02d} {U[n]}',f'front/{i+1:02d}_u.png') for i,n in enumerate(F) if n in U]
P='/mnt/project-files/card_ref/'
sheet(nrm[:12],'いまのカード（表・ふつう）1/2',P+'cards_normal_1.png')
sheet(nrm[12:]+[('back.png','うら（共通）','back/back.png')],'いまのカード（表・ふつう）2/2 ＋ うら',P+'cards_normal_2.png')
sheet(uq[:12],'いまのカード（表・ユニーク）1/2',P+'cards_unique_1.png')
sheet(uq[12:],'いまのカード（表・ユニーク）2/2',P+'cards_unique_2.png')
