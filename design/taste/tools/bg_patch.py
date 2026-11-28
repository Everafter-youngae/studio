"""배경 손질 + 단상 가림판.

  python3 bg_patch.py   (design/taste 에서)

1) bg-world.png 의 단상 천에 있던 파란 새 무늬를 지움 — 푸른 점을 주변 천 색으로 메움 (2026-11-28 요청)
2) 단상(과 그 앞 작은 랜턴) 모양만 떠서 lectern-front.png 로 — 사회자 위에 한 번 더 그리는 가림판
"""
from PIL import Image,ImageDraw
bg=Image.open('bg-world.png').convert('RGB');p=bg.load()
BOX=(40,156,80,196)   # 단상 앞면
blue=lambda c:c[0]<max(c[1],c[2])+4   # 천·나무는 붉은 기운이 가장 셈 — 그보다 초록·파랑이 센 점이 새 무늬와 그 번짐
todo={(x,y) for x in range(BOX[0],BOX[2]) for y in range(BOX[1],BOX[3]) if blue(p[x,y])}
print('blue pixels on lectern',len(todo))
while todo:
  done=set()
  for x,y in todo:
    ns=[p[i,j] for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if (i,j) not in todo]
    if len(ns)>=2:p[x,y]=tuple(sum(c[k] for c in ns)//len(ns) for k in range(3));done.add((x,y))
  if not done:break
  todo-=done
bg.save('bg-world.png')
im=bg.convert('RGBA');m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
d.polygon([(36,153),(80,152),(80,200),(39,200),(35,164)],fill=255)
d.polygon([(29,182),(46,182),(46,203),(29,203)],fill=255)
out=Image.new('RGBA',im.size,(0,0,0,0));out.paste(im,mask=m);out.crop((24,148,84,206)).save('lectern-front.png')
print('lectern-front.png updated')

# 3) 아래쪽 문 — 앞쪽 벽이라 인물보다 '앞'에 그림(고정 가림). 문틀(아치 돌·기둥)과 두 문짝을 따로 떠냄.
#    문 열림: 문짝을 경첩 쪽으로 접고, 문 안쪽은 빛 색으로 채움 (still-scene / taste 에서).
#    좌표(월드 점): 문짝 x 111~177, 꼭대기 y 411(둥근 윗부분 중심 144,433), 문턱 y 474. 문틀 바깥 x 95~193.
import math
DOOR=dict(x0=111,x1=177,cx=144,cy=433,rx=33.5,ry=22.5,bot=474)
def opening(x,y):
  if not(DOOR['x0']<=x<=DOOR['x1'] and y<=DOOR['bot']):return False
  if y>=DOOR['cy']:return True
  return ((x+.5-DOOR['cx'])/DOOR['rx'])**2+((y+.5-DOOR['cy'])/DOOR['ry'])**2<=1
def frame_px(x,y):
  if not(95<=x<=193 and y<=479):return False
  if y>=DOOR['cy']:return True
  return ((x+.5-DOOR['cx'])/49)**2+((y+.5-DOOR['cy'])/35)**2<=1
X0,Y0,X1,Y1=92,396,197,480
fr=Image.new('RGBA',(X1-X0,Y1-Y0),(0,0,0,0));lf=Image.new('RGBA',(DOOR['cx']+1-DOOR['x0'],Y1-Y0),(0,0,0,0));rt=Image.new('RGBA',(DOOR['x1']-DOOR['cx'],Y1-Y0),(0,0,0,0))
for y in range(Y0,Y1):
  for x in range(X0,X1):
    c=p[x,y]+(255,)
    if opening(x,y):
      if x<=DOOR['cx']:lf.putpixel((x-DOOR['x0'],y-Y0),c)
      else:rt.putpixel((x-DOOR['cx']-1,y-Y0),c)
    elif frame_px(x,y):fr.putpixel((x-X0,y-Y0),c)
fr.save('door-frame.png');lf.save('door-leaf-l.png');rt.save('door-leaf-r.png')
op=Image.new('L',(X1-X0,Y1-Y0),0)
for y in range(Y0,Y1):
  for x in range(X0,X1):
    if opening(x,y):op.putpixel((x-X0,y-Y0),255)
op.save('door-opening-mask.png')
print('door: frame/leaves at',(X0,Y0),'leaf-l at',(DOOR['x0'],Y0),'leaf-r at',(DOOR['cx']+1,Y0))
