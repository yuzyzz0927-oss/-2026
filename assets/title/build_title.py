# トップ画面の 絵を index.html に 入れなおす： python3 assets/title/build_title.py（title_bg.webp・plate_*.png を かえた とき）
import base64,re,pathlib
D=pathlib.Path(__file__).parent;P=D.parent.parent/'index.html';s=P.read_text(encoding='utf8')
u=lambda n,t:f"url(data:image/{t};base64,{base64.b64encode((D/n).read_bytes()).decode()})"
css=':root{--tbg:'+u('title_bg.webp','webp')+';--py:'+u('plate_yellow.png','png')+';--pc:'+u('plate_cream.png','png')+'}'
s,n=re.subn(r'(<style id="titleArt">)[^<]*(</style>)',lambda m:m[1]+css+m[2],s);assert n==1
P.write_text(s,encoding='utf8')
