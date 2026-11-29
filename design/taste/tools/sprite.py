"""GPT 캐릭터 시트의 한 그림 → 투명 배경 스프라이트 칸.

  python3 sprite.py 시트.png 출력.png --box x0 y0 x1 y1 --height 85 --cell 72 96 --anchor 36 93 [--colors 32]

1) 영역을 자르고  2) 테두리에서부터 '밝고 채도 낮은 색'을 채워 지움 — 크림 바탕과, 윤곽선과 바탕 사이의 밝은 회색 중간 픽셀까지.
   윤곽선 안쪽의 흰 셔츠·진주·카드는 바깥과 이어지지 않으므로 남음
3) 그림의 머리 꼭대기~발끝이 --height 점이 되게 면적 평균으로 줄이고  4) 반투명을 0/1 로
5) 가장자리에 남은 밝은 무채색 점은 짙은 갈색 윤곽으로  6) 색을 모으고  7) 발끝 가운데를 칸의 기준점(--anchor)에 맞춰 놓음.
"""
import argparse
from collections import deque
from PIL import Image
a=argparse.ArgumentParser();a.add_argument('src');a.add_argument('dst')
a.add_argument('--box',nargs=4,type=int,required=True);a.add_argument('--height',type=float);a.add_argument('--scale',type=float,help='--height 대신: 원본 픽셀 → 점 배율. 인사처럼 키가 줄어드는 프레임은 대기 프레임의 배율을 그대로')
a.add_argument('--cell',nargs=2,type=int,default=[72,96]);a.add_argument('--anchor',nargs=2,type=int,default=[36,93])
a.add_argument('--colors',type=int,default=32);a.add_argument('--flip',action='store_true',help='좌우 뒤집기');a.add_argument('--tol',type=int,default=34)
o=a.parse_args()
src=Image.open(o.src);pre=None
if src.mode in ('RGBA','LA','P'):   # 이미 바탕을 지운 PNG: 그 투명 정보를 그대로 믿음(다시 지우지 않음).
  src=src.convert('RGBA')           # 면사포처럼 윤곽이 연한 곳은 '밝은 색 지우기'가 안으로 번지기 때문.
  # 바탕을 지운 도구가 남긴 빨간 테두리 자국: 투명과 맞닿은 선명한 빨간 점을 바깥부터 세 겹까지 지움(입 안의 빨강은 투명과 닿지 않아 남음)
  sp_=src.load();SW,SH=src.size
  for _ in range(3):
    kill=[(x,y) for y in range(SH) for x in range(SW) if sp_[x,y][3] and sp_[x,y][0]>190 and sp_[x,y][1]<110 and sp_[x,y][2]<110
          and any(not(0<=i<SW and 0<=j<SH) or sp_[i,j][3]==0 for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)))]
    for x,y in kill:sp_[x,y]=(0,0,0,0)
    if not kill:break
  if src.getextrema()[3][0]==0:pre=src.crop(tuple(o.box)).split()[3].point(lambda v:255 if v>=128 else 0)   # 거의 투명한 점(바탕 찌꺼기)은 바탕으로
  base=Image.new('RGB',src.size,(251,246,238));base.paste(src,mask=src.split()[3]);src=base
im=src.convert('RGB').crop(tuple(o.box));W,H=im.size;px=im.load()
bg=[[False]*W for _ in range(H)];q=deque()
def light(c):   # 밝고(휘도 150↑) 채도 낮은(0.16↓) 색 = 바탕이거나 바탕과 섞인 중간 픽셀
  mx,mn=max(c),min(c);return (0.299*c[0]+0.587*c[1]+0.114*c[2])>150 and (mx-mn)/max(mx,1)<0.16
for x in range(W):q+=[(x,0),(x,H-1)]
for y in range(H):q+=[(0,y),(W-1,y)]
q=deque((x,y) for x,y in q if light(px[x,y]))
if pre is not None:
  ap=pre.load();q=deque()
  for y in range(H):
    for x in range(W):bg[y][x]=ap[x,y]==0
for x,y in q:bg[y][x]=True
while q:
  x,y=q.popleft();c=px[x,y]
  for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if 0<=i<W and 0<=j<H and not bg[j][i] and light(px[i,j]):bg[j][i]=True;q.append((i,j))
rgba=im.convert('RGBA');p=rgba.load()
for y in range(H):
  for x in range(W):
    if bg[y][x]:p[x,y]=(0,0,0,0)
# 가장 큰 덩어리만: 반짝이·느낌표 같은 떨어진 효과 표시와, 잘린 옆 프레임 조각을 버림
seen=[[False]*W for _ in range(H)];best=[]
for y0 in range(H):
  for x0 in range(W):
    if bg[y0][x0] or seen[y0][x0]:continue
    comp=[];dq=deque([(x0,y0)]);seen[y0][x0]=True
    while dq:
      x,y=dq.popleft();comp.append((x,y))
      for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0<=i<W and 0<=j<H and not bg[j][i] and not seen[j][i]:seen[j][i]=True;dq.append((i,j))
    if len(comp)>len(best):best=comp
keep=set(best)
for y in range(H):
  for x in range(W):
    if not bg[y][x] and (x,y) not in keep:p[x,y]=(0,0,0,0)
bb=rgba.getbbox();fig=rgba.crop(bb)
k=o.scale if o.scale else o.height/fig.height
print('source figure height',fig.height,'scale',round(k,4))
w,h=max(1,round(fig.width*k)),round(fig.height*k)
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
# 실루엣 다듬기: 한 점짜리 돌기·외톨이는 지우고(이웃 불투명 1개 이하), 작은 구멍은 메움(이웃 불투명 3개 이상)
N4=lambda x,y:[(i,j) for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=i<w and 0<=j<h]
for _ in range(2):
  kill=[(x,y) for y in range(h) for x in range(w) if sp[x,y][3] and sum(1 for i,j in N4(x,y) if sp[i,j][3])<=1]
  fill=[(x,y) for y in range(h) for x in range(w) if not sp[x,y][3] and sum(1 for i,j in N4(x,y) if sp[i,j][3])>=3]
  for x,y in kill:sp[x,y]=(0,0,0,0)
  for x,y in fill:
    ns=[sp[i,j] for i,j in N4(x,y) if sp[i,j][3]]
    if ns:sp[x,y]=tuple(sum(c[k] for c in ns)//len(ns) for k in range(3))+(255,)
# 가장자리 정리: 투명과 맞닿은 점 중 밝은 무채색은 안쪽 이웃을 짙은 갈색 쪽으로 끌어내린 색으로
OL=(58,36,36);edge=[]
for y in range(h):
  for x in range(w):
    if sp[x,y][3] and light(sp[x,y][:3]) and any(not(0<=i<w and 0<=j<h) or sp[i,j][3]==0 for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1))):edge.append((x,y))
for x,y in edge:
  inner=[sp[i,j][:3] for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=i<w and 0<=j<h and sp[i,j][3] and (i,j) not in edge]
  base=inner[0] if inner else OL
  sp[x,y]=tuple(round(base[k]*.38+OL[k]*.62) for k in range(3))+(255,)
print('edge pixels darkened',len(edge))
# 윤곽선 색 통일: 바깥 두 겹에서 '윤곽선 노릇을 하는' 점(어둡거나 무채색이거나 푸른 점)을
# 밝기는 그대로, 따뜻한 짙은 갈색 계열로. GPT 는 윤곽을 남색(신부)·회색·순검정으로 그리기도 해서
# 따뜻한 바닥 위에서 인물 둘레가 차갑게 보임 (2026-11-28).
RAMP=[(26,16,16),(48,30,28),(72,46,40),(100,66,56),(134,94,78)]
lum=lambda c:0.299*c[0]+0.587*c[1]+0.114*c[2]
def ring(pts):
  out=set()
  for x,y in pts:
    for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
      if 0<=i<w and 0<=j<h and sp[i,j][3] and (i,j) not in pts:out.add((i,j))
  return out
r1={(x,y) for y in range(h) for x in range(w) if sp[x,y][3] and any(not(0<=i<w and 0<=j<h) or sp[i,j][3]==0 for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)))}
r2=ring(r1);warm=0
for x,y in r1|r2:
  c=sp[x,y][:3];L=lum(c);mx,mn=max(c),min(c);sat=(mx-mn)/max(mx,1)
  if L<150 and (c[2]>c[0] or sat<0.22):
    t=RAMP[min(len(RAMP)-1,int(L/150*len(RAMP)))];sp[x,y]=t+(255,);warm+=1
print('outline pixels warmed',warm)
rgb=Image.new('RGB',(w,h),(255,0,255));rgb.paste(sm,mask=sm.split()[3])
qd=rgb.quantize(colors=o.colors+1,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
out=Image.new('RGBA',(w,h),(0,0,0,0));op=out.load();qp=qd.load();ap=sm.load()
for y in range(h):
  for x in range(w):
    if ap[x,y][3]:op[x,y]=qp[x,y]+(255,)
cell=Image.new('RGBA',tuple(o.cell),(0,0,0,0));ax,ay=o.anchor
cell.paste(out,(ax-w//2,ay-h+1),out)
if o.flip:cell=cell.transpose(Image.FLIP_LEFT_RIGHT)
cell.save(o.dst);print(o.dst,'figure',(w,h),'colors',len(set(c for c in out.getdata() if c[3])))
