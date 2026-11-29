"""애니메이션 안정화 — '한 사람의 얼굴은 하나만'.

GPT 는 프레임마다 인물을 새로 그려서(대기 두 장의 머리 점 31~33%, 말하기 61% 가 다름 — 2026-11-28 측정)
가만히 있어도 머리가 끓듯이 바뀌고, 소개·손 흔들기·행진 그림은 아예 다른 얼굴이 됨.
그래서 각 인물의 **대기 0번 머리**를 기준으로, 다른 프레임에는 그 머리를 옮겨 심는다.
  - 맞추는 기준: 머리 꼭대기 줄 + 머리 가운데(위 12줄의 가로 가운데). 크기는 머리 폭(꼭대기 8~28줄의 가운데값)으로 비교해
    6% 넘게 다르면 기준 머리를 그 비율로 줄이거나 키워서 심음(행진 그림의 두 사람은 약 13% 작음).
  - 대기: 기준 한 장 + 머리·어깨 1점 숨쉬기
  - 말하기(사회자): 다른 그림의 입을 붙이지 않고, 기준 얼굴 위에 입을 점으로 그림 — 반쯤 열림/열림
  - 사회자 눈동자: 회색·녹색으로 쏠린 점을 갈색으로
  - 인사는 머리가 실제로 움직이므로 손대지 않음
design/taste 에서: python3 tools/stabilize.py   (frames.sh 끝에서 부름)
"""
from PIL import Image
from statistics import median
L=lambda n:Image.open(n+'.png').convert('RGBA')
HEAD_H={'mc':50,'groom':50,'bride':50}      # 기준 프레임의 머리 높이 — 턱과 목까지(44 는 입 바로 아래라 턱선이 남았음)
def geo(im,x0=0,x1=None):
  p=im.load();w,h=im.size;x1=x1 or w
  rows=[[x for x in range(x0,x1) if p[x,y][3]] for y in range(h)]
  top=next(y for y in range(h) if rows[y])
  c=[x for y in range(top,top+12) for x in rows[y]];cx=(min(c)+max(c))/2
  wid=median([(r[-1]-r[0]+1) for r in rows[top+8:top+28] if r])
  return top,cx,wid
def band(base,H):
  t,cx,wid=geo(base);w=base.width
  b=base.crop((0,t,w,t+H));p=b.load();half=wid/2+2
  for y in range(b.height):
    for x in range(b.width):
      if abs(x+.5-cx)>half:p[x,y]=(0,0,0,0)
  return b,cx,wid
def plant(base,H,tgt,x0=0,x1=None,clear=.8,grow=2,keep_white=False):
  b,bcx,bw=band(base,H);tt,tcx,tw=geo(tgt,x0,x1);k=tw/bw
  if abs(k-1)>.06:
    nb=b.resize((max(1,round(b.width*k)),max(1,round(b.height*k))),Image.LANCZOS);q=nb.load()
    for y in range(nb.height):
      for x in range(nb.width):
        c=q[x,y];q[x,y]=(c[0],c[1],c[2],255) if c[3]>=128 else (0,0,0,0)
    b,bcx=nb,bcx*k
  else:k=1
  out=tgt.copy();o=out.load();W,Hh=out.size;half=tw/2+grow;x1=x1 or W
  for y in range(tt,min(Hh,tt+int((H if k==1 else H/k*k)*0+tw/bw*H*clear))):
    for x in range(max(x0,int(tcx-half)),min(x1,int(tcx+half)+1)):
      c=o[x,y]
      if keep_white and c[3] and min(c[:3])>205 and max(c[:3])-min(c[:3])<28:continue   # 옆 사람의 면사포(흰 무채색)는 남김
      o[x,y]=(0,0,0,0)
  dx=round(tcx-bcx);bp=b.load()
  for y in range(b.height):
    for x in range(b.width):
      c=bp[x,y]
      if c[3] and 0<=x+dx<W and 0<=tt+y<Hh:o[x+dx,tt+y]=c
  return out
def warm_eyes(im,top):
  """사회자 눈동자: 눈 줄(꼭대기+22~+36)의 회색·녹색 기운 점 → 같은 밝기의 갈색"""
  p=im.load()
  for y in range(top+22,top+37):
    for x in range(18,54):
      r,g,b,a=p[x,y]
      if not a:continue
      lum=.299*r+.587*g+.114*b;mx,mn=max(r,g,b),min(r,g,b)
      if 40<lum<150 and (g>=r or (mx-mn)/max(mx,1)<.15):
        t=lum/150;p[x,y]=(round(70+t*95),round(40+t*62),round(32+t*45),255)
  return im
def mouth(base,kind):
  """기준 얼굴의 입 자리에 말하는 입을 그림. 원래 입(윤곽 짙은 갈색·안쪽 연어색·아랫입술 적갈색)과 같은 따뜻한 색으로,
     자리부터 주변 피부색으로 정리한 뒤 둥글게. (처음 그린 입은 짙고 테두리가 두꺼워 이를 드러낸 것처럼 보였음)"""
  im=base.copy();p=im.load();t,cx,_=geo(im)
  # 입 자리 = 원래 입의 '짙은 윤곽선 줄'. (붉은 점의 가운데로 찾으면 볼터치가 섞여 왼쪽 위로 밀렸음 — 2026-11-28)
  dark=[(x,y) for y in range(t+36,t+43) for x in range(int(cx)-8,int(cx)+11)
        if p[x,y][3] and sum(p[x,y][:3])<420 and p[x,y][0]>=p[x,y][1]>=p[x,y][2]]
  top=min(y for _,y in dark);row=[x for x,y in dark if y==top]
  mx=round((min(row)+max(row))/2);my=top+1          # my-1 = 윤곽선 줄
  skin=p[mx-6,my-2]
  for y in range(my-2,my+5):
    for x in range(mx-4,mx+5):p[x,y]=skin
  O,R,T=(126,69,53,255),(168,68,60,255),(232,137,122,255)
  rows={'half':['.OOOOO.','ORRRRRO','.OTTTO.','..OOO..'],
        'open':['.OOOOO.','ORRRRRO','ORTTTRO','.OTTTO.','..OOO..']}[kind]
  for j,r in enumerate(rows):
    for i,ch in enumerate(r):
      if ch!='.':p[mx-3+i,my-1+j]={'O':O,'R':R,'T':T}[ch]
  return im
def breathe(im,H):
  t,_,_=geo(im);out=Image.new('RGBA',im.size,(0,0,0,0))
  out.alpha_composite(im.crop((0,t+H,im.width,im.height)),(0,t+H))
  out.alpha_composite(im.crop((0,0,im.width,t+H)),(0,1))
  return out

# ── 사회자 ── 기준 얼굴 하나: 대기·말하기·소개 모두 같은 얼굴
mc=warm_eyes(L('mc-idle-0'),geo(L('mc-idle-0'))[0]);mc.save('mc-idle-0.png')
breathe(mc,HEAD_H['mc']).save('mc-idle-1.png')
mouth(mc,'open').save('mc-talk-0.png');mouth(mc,'half').save('mc-talk-1.png')
plant(mc,44,L('mc-intro')).save('mc-intro.png')   # 턱까지만 — 목까지(50줄) 옮기면 기준 그림의 마이크가 따라와 턱 옆에 떠 있었음
mc.save('mc-bow-0.png')                              # 인사 첫 장 = 기준 얼굴(인사가 시작될 때 얼굴이 바뀌지 않게)
for n in ['mc-bow-1','mc-bow-2']:warm_eyes(L(n),geo(L(n))[0]).save(n+'.png')
# ── 신랑·신부 ── 대기 0번 머리를 손 흔들기·걷기에
# 신부 기준 얼굴 = 새로 받은 정면 인사 그림의 첫 장(손 흔들기·인사와 같은 그림이라 그 둘은 원본 그대로 이어짐).
# 처음 시트의 대기 얼굴을 손 흔들기에 덮어씌우면 얼굴 크기·면사포·목선이 달라 목과 몸통 사이에 이음매가 생겼음(2026-11-28)
L('bride-bow-0').save('bride-idle-0.png')
for w in ['groom','bride']:
  b=L(w+'-idle-0');H=HEAD_H[w]
  breathe(b,H).save(w+'-idle-1.png')
  for n in [f'{w}-walk-down-{i}' for i in range(4)]:plant(b,H,L(n)).save(n+'.png')
  b.save(w+'-bow-0.png')                                 # 인사 첫 장 = 기준 얼굴
  if w=='bride':
    # 손 흔들기는 인사와 다른 그림이라, 작게 줄이면 귀·턱 선이 얼굴 윤곽과 겹쳐 '얼굴이 두 겹'으로 보였음(2026-11-29)
    # → 기준 얼굴을 턱까지 덮되 원래 그림은 지우지 않음(지우면 얼굴 옆의 손이 지워짐)
    for n in ['bride-wave-0','bride-wave-1']:
      raw=L(n);out=plant(b,44,raw,clear=0);rp=raw.load();o=out.load();bp=b.load();W_,H_=out.size
      # 덮은 얼굴 위로 '손'을 다시 올림: 원본의 피부색 점 중 기준 그림에서는 피부가 아닌 자리(=손·팔) + 그 윤곽
      skin=lambda c:c[3] and c[0]>200 and 150<c[1]<225 and 120<c[2]<205 and c[0]-c[2]>25
      hand={(x,y) for y in range(H_) for x in range(W_) if skin(rp[x,y]) and not skin(bp[x,y]) and x<W_*.45}
      for x,y in hand:o[x,y]=rp[x,y]
      for x,y in hand:
        for i,j in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
          if 0<=i<W_ and 0<=j<H_ and (i,j) not in hand and rp[i,j][3] and sum(rp[i,j][:3])<330:o[i,j]=rp[i,j]
      out.save(n+'.png')
  if w=='groom':
    # 손 든 장면: 대기 그림 전체 + 원본에서 들어 올린 팔만. (얼굴만 덮으면 윙크 그림의 목·턱 선이 남았음)
    raw=L('groom-wave-1');rp=raw.load();out=b.copy();o=out.load();W_,H_=out.size
    t=geo(b)[0]
    for y in range(t+44,t+78):              # 대기 그림의 늘어뜨린 오른팔(화면 오른쪽) 지우기 — 어깨 아래부터(위까지 지우면 턱 옆에 구멍)
      for x in range(47,W_):o[x,y]=(0,0,0,0)
    for y in range(H_):                       # 원본의 팔·손: 머리 오른쪽 바깥(위쪽은 x≥54), 어깨 아래는 x≥46
      for x in range(W_):
        c=rp[x,y]
        if c[3] and ((y<t+44 and x>=54) or (t+44<=y<t+78 and x>=46)):o[x,y]=c
    out.save('groom-wave-1.png')
    # 인사 2번째 장: 원본은 한쪽 눈만 감겨 있고, 뒤집어 맞춘 눈도 내리뜬 것처럼 보였음 → 두 눈 모두 편안히 감은 눈을 그림
    im=L('groom-bow-1');p=im.load();sk=p[36,50];K=(58,36,34,255)
    for (cx,cy) in ((26,44),(44,42)):
      for y in range(cy-4,cy+4):
        for x in range(cx-5,cx+6):
          c=p[x,y]
          if c[3] and .299*c[0]+.587*c[1]+.114*c[2]<175:p[x,y]=sk
      for i,ch in enumerate('.KKKKK.'):
        if ch=='K':p[cx-3+i,cy]=K
      p[cx-3,cy+1]=K;p[cx+3,cy+1]=K
    im.save('groom-bow-1.png')
  up=[f'{w}-walk-up-{i}' for i in range(4)];bb=L(up[1])                       # 뒷모습은 뒷모습끼리
  for n in up:(bb if n==up[1] else plant(bb,H,L(n))).save(n+'.png')
# ── 손잡고 걷는 두 사람 ── 정면(행진)에는 각자의 대기 머리를(크기 맞춰)
for i in range(4):
  n=f'couple-walk-down-{i}';im=L(n)
  # 행진 그림의 원래 머리가 더 커서, 원래 턱선이 남지 않게 머리 전체(1.0)와 폭 +4 를 비우고 심음
  im=plant(L('groom-idle-0'),HEAD_H['groom'],im,0,60,clear=1.0,grow=4,keep_white=True);im=plant(L('bride-idle-0'),44,im,60,120,clear=1.0,grow=0);im.save(n+'.png')   # 신부: 턱까지만(44줄 — 50줄이면 드러난 어깨·목선이 따라와 가슴께에 겹침), 넓게 비우면 면사포가 지워져 빈칸
# 손잡고 걷는 뒷모습(입장)은 손대지 않음 — 얼굴이 안 보여 사람이 바뀌어 보이지 않고, 머리를 옮겨 심으면 머리·면사포가 끊겨 보였음
# ── 행진 끝 뽀뽀 ── 첫 장(정면)은 행진처럼 두 사람의 기준 얼굴을, 마주 보는 2·3장은 원본 얼굴에 신랑 머리색만 기준 신랑과 맞춤
im=L('couple-kiss-0')
im=plant(L('groom-idle-0'),HEAD_H['groom'],im,0,60,clear=1.0,grow=4,keep_white=True);im=plant(L('bride-idle-0'),44,im,60,120,clear=1.0,grow=0);im.save('couple-kiss-0.png')
def hairish(c):r,g,b,a=c;return a and r>=g>=b and r-b>18 and 25<(.299*r+.587*g+.114*b)<150
gb=L('groom-idle-0');gp=gb.load();gt=geo(gb)[0]
ref=[gp[x,y][:3] for y in range(gt,gt+18) for x in range(gb.width) if hairish(gp[x,y])]
for n in ['couple-kiss-1','couple-kiss-2']:
  im=L(n);p=im.load();t=geo(im,0,60)[0]
  src_=[p[x,y][:3] for y in range(t,t+18) for x in range(0,64) if hairish(p[x,y])]
  k=[median([c[i] for c in ref])/max(1,median([c[i] for c in src_])) for i in range(3)]
  for y in range(t,t+40):
    for x in range(0,66):
      if hairish(p[x,y]):c=p[x,y];p[x,y]=tuple(min(255,round(c[i]*k[i])) for i in range(3))+(255,)
  im.save(n+'.png')
print('stabilized: one face per person')
