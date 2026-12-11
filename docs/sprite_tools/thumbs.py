# 図鑑の 一覧用 サムネイル（CARD_TH）を index.html の 画像から 作りなおす
import re,base64,io,sys
from PIL import Image
p=sys.argv[1];s=open(p,encoding='utf8').read()
def dec(d):return Image.open(io.BytesIO(base64.b64decode(d)))
def th(d,w):
    im=dec(d);h=round(im.height*w/im.width);im=im.convert('RGBA' if im.mode in('RGBA','LA','P') else 'RGB').resize((w,h),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=74,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
out={'front':{},'fx':{},'back':{}}
m=re.search(r'TC_IMG=\{base:"data:image/\w+;base64,([A-Za-z0-9+/=]+)",gold:"data:image/\w+;base64,([A-Za-z0-9+/=]+)"',s)
out['base']=th(m.group(1),270);out['gold']=th(m.group(2),270)
for k,d in re.findall(r'CARD_ART\.front\[["\']([^"\']+)["\']\]\s*=\s*["\']data:image/\w+;base64,([A-Za-z0-9+/=]+)',s):out['front'][k]=th(d,240)
for k,d in re.findall(r'CARD_ART\.fx\[["\']([^"\']+)["\']\]\s*=\s*["\']data:image/\w+;base64,([A-Za-z0-9+/=]+)',s):out['fx'][k]=th(d,270)
for k,d in re.findall(r'CARD_ART\.back\[["\']([^"\']+)["\']\]\s*=\s*["\']data:image/\w+;base64,([A-Za-z0-9+/=]+)',s):out['back'][k]=th(d,270)
import json
blk='/*CARD_TH*/const CARD_TH='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';/*CARD_TH_END*/\n'
if '/*CARD_TH*/' in s:
    a=s.find('/*CARD_TH*/');b=s.find('/*CARD_TH_END*/')+len('/*CARD_TH_END*/\n');s=s[:a]+blk+s[b:]
else:
    a=s.find('function tcCard(');s=s[:a]+blk+s[a:]
open(p,'w',encoding='utf8').write(s)
print('thumbs',len(out['front']),len(out['fx']),len(out['back']),round(len(blk)/1024),'KB')
