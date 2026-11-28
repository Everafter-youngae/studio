"""GPT 그림 → 게임 점 격자.

  python3 normalize.py 입력.png 출력.png --box x0 y0 x1 y1 --size 192 320 [--colors 48]

1) 영역을 잘라  2) 면적 평균(BOX)으로 목표 점 수까지 줄이고  3) 색을 N개로 모아(디더링 없음)
4) 한 점짜리 외톨이 색을 이웃 다수색으로 바꿔 번짐 자국을 지웁니다.
결과는 1점 = 1px 원본. 화면에서는 정수 배로만 키웁니다.
"""
import sys,argparse
from collections import Counter
from PIL import Image
a=argparse.ArgumentParser();a.add_argument('src');a.add_argument('dst')
a.add_argument('--box',nargs=4,type=int);a.add_argument('--size',nargs=2,type=int,required=True);a.add_argument('--colors',type=int,default=48)
o=a.parse_args()
im=Image.open(o.src).convert('RGB')
if o.box:im=im.crop(tuple(o.box))
w,h=o.size
small=im.resize((w,h),Image.BOX)
q=small.quantize(colors=o.colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
px=q.load();out=q.copy();po=out.load()
for y in range(h):
  for x in range(w):
    c=px[x,y];n=[px[i,j] for i,j in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if 0<=i<w and 0<=j<h]
    if c not in n:
      top,k=Counter(n).most_common(1)[0]
      if k>=3:po[x,y]=top
out.save(o.dst)
print(o.dst,out.size,len(set(out.getdata())),'colors')
