"""GPT 캐릭터 시트의 한 그림 → 투명 배경 스프라이트 칸.

  python3 sprite.py 시트.png 출력.png --box x0 y0 x1 y1 --height 85 --cell 72 96 --anchor 36 93 [--colors 32]

1) 영역을 자르고  2) 테두리에서부터 바탕색(크림)을 채워 지움 — 윤곽선 안쪽 흰 셔츠는 남음
3) 그림의 머리 꼭대기~발끝이 --height 점이 되게 면적 평균으로 줄이고  4) 반투명을 0/1 로
5) 색을 모으고  6) 발끝 가운데를 칸의 기준점(--anchor)에 맞춰 놓음.
"""
import argparse
from collections import deque
from PIL import Image
a=argparse.ArgumentParser();a.add_argument('src');a.add_argument('dst')
a.add_argument('--box',nargs=4,type=int,required=True);a.add_argument('--height',type=float,required=True)
a.add_argument('--cell',nargs=2,type=int,default=[72,96]);a.add_argument('--anchor',nargs=2,type=int,default=[36,93])
a.add_argument('--colors',type=int,default=32);a.add_argument('--tol',type=int,default=34)
o=a.parse_args()
im=Image.open(o.src).convert('RGB').crop(tuple(o.box));W,H=im.size;px=im.load()
bg=[[False]*W for _ in range(H)];q=deque()
def near(c,d):return sum((c[i]-d[i])**2 for i in range(3))<=o.tol*o.tol
for x in range(W):q+=[(x,0),(x,H-1)]
for y in range(H):q+=[(0,y),(W-1,y)]
for x,y in q:bg[y][x]=True
while q:
  x,y=q.popleft();c=px[x,y]
  for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if 0<=i<W and 0<=j<H and not bg[j][i] and near(px[i,j],c) and sum(px[i,j])>600:bg[j][i]=True;q.append((i,j))
rgba=im.convert('RGBA');p=rgba.load()
for y in range(H):
  for x in range(W):
    if bg[y][x]:p[x,y]=(0,0,0,0)
bb=rgba.getbbox();fig=rgba.crop(bb)
k=o.height/fig.height;w,h=max(1,round(fig.width*k)),round(fig.height*k)
# 색은 '불투명한 점만'의 평균이 되게: 알파를 곱해 줄이고 다시 나눔
pm=Image.new('RGBA',fig.size);pp=pm.load();fp=fig.load()
for y in range(fig.height):
  for x in range(fig.width):
    r,g,b,al=fp[x,y];pp[x,y]=(r*al//255,g*al//255,b*al//255,al)
sm=pm.resize((w,h),Image.BOX);sp=sm.load()
for y in range(h):
  for x in range(w):
    r,g,b,al=sp[x,y]
    sp[x,y]=(min(255,r*255//al),min(255,g*255//al),min(255,b*255//al),255) if al>=128 else (0,0,0,0)
rgb=Image.new('RGB',(w,h),(255,0,255));rgb.paste(sm,mask=sm.split()[3])
qd=rgb.quantize(colors=o.colors+1,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
out=Image.new('RGBA',(w,h),(0,0,0,0));op=out.load();qp=qd.load();ap=sm.load()
for y in range(h):
  for x in range(w):
    if ap[x,y][3]:op[x,y]=qp[x,y]+(255,)
cell=Image.new('RGBA',tuple(o.cell),(0,0,0,0));ax,ay=o.anchor
cell.paste(out,(ax-w//2,ay-h+1),out)
cell.save(o.dst);print(o.dst,'figure',(w,h),'colors',len(set(c for c in out.getdata() if c[3])))
