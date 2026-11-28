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
