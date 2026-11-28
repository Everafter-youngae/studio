"""애니메이션 안정화 — GPT 가 프레임마다 인물을 새로 그려서 생기는 '끓음(boiling)'을 없앰.
   (측정 2026-11-28: 대기 두 장의 머리 점 31~33%, 말하기 두 장은 61% 가 서로 다름)

   원칙: 움직이지 않아야 할 부분은 한 장의 그림을 계속 쓴다.
   - 대기: 기준 한 장 + 머리·어깨만 1점 내린 숨쉬기 (GPT 두 번째 장은 버림)
   - 말하기: 기준 얼굴에 입만 말하기 프레임에서 옮겨 붙임
   - 박수·걷기: 한 동작 안에서는 기준 프레임의 머리를 다른 프레임에 옮겨 심음(머리 위치는 프레임마다 재서 맞춤)
   - 인사: 머리가 실제로 움직이므로 손대지 않음
   design/taste 에서: python3 tools/stabilize.py   (frames.sh 끝에서 부름)
"""
from PIL import Image
L=lambda n:Image.open(n+'.png').convert('RGBA')
def head(im,rows=12):
  p=im.load();w,h=im.size
  top=next(y for y in range(h) if any(p[x,y][3] for x in range(w)))
  xs=[x for y in range(top,top+rows) for x in range(w) if p[x,y][3]]
  return top,(min(xs)+max(xs))/2
def transplant(base,tgt,H):
  """base 의 머리 띠(꼭대기부터 H 줄)를 tgt 의 머리 위치에 옮겨 심음. tgt 의 머리카락 구역(위쪽 75%)은 먼저 비움."""
  tb,cb=head(base);tt,ct=head(tgt);dx,dy=round(ct-cb),tt-tb
  out=tgt.copy();o=out.load();bp=base.load();w,h=out.size
  for y in range(tt,min(h,tt+int(H*.75))):
    for x in range(w):o[x,y]=(0,0,0,0)
  for y in range(tb,min(h,tb+H)):
    for x in range(w):
      c=bp[x,y]
      if c[3] and 0<=x+dx<w and 0<=y+dy<h:o[x+dx,y+dy]=c
  return out
def family(names,base_i,H):
  ims=[L(n) for n in names];b=ims[base_i]
  for n,im in zip(names,ims):
    (b if im is b else transplant(b,im,H)).save(n+'.png')
def breathe(who,H):
  b=L(who+'-idle-0');top,_=head(b);out=Image.new('RGBA',b.size,(0,0,0,0))
  out.alpha_composite(b.crop((0,top+H,b.width,b.height)),(0,top+H))
  out.alpha_composite(b.crop((0,0,b.width,top+H)),(0,1))   # 머리·어깨 1점 아래로
  out.save(who+'-idle-1.png')
def mouthy(c):   # 입술·입 안·혀 색
  r,g,b,a=c;return a and ((r>120 and g<125 and b<125 and r-g>40) or (r+g+b)<200)
def talk(base_n,src_n,out_n,box):
  b=L(base_n);s=L(src_n);bp=b.load();sp=s.load();x0,y0,x1,y1=box
  for y in range(y0,y1):
    for x in range(x0,x1):
      if mouthy(sp[x,y]) or mouthy(bp[x,y]):bp[x,y]=sp[x,y]
  b.save(out_n+'.png')
H={'mc':42,'groom':42,'bride':44,'couple':42}
# 말하기: 기준 얼굴(대기 0) + 입만. talk-0 = 크게 벌림, talk-1 = 기준(다문 입)
talk('mc-idle-0','mc-talk-0','mc-talk-0',(35,45,49,54));L('mc-idle-0').save('mc-talk-1.png')
for w in ['mc','groom','bride']:breathe(w,H[w])
family(['mc-clap-0','mc-clap-1'],0,H['mc'])
for w in ['groom','bride']:
  family([w+'-clap-0',w+'-clap-1'],0,H[w])
  for d in ['down','up']:family([f'{w}-walk-{d}-{i}' for i in range(4)],1,H[w])
for d in ['down','up']:family([f'couple-walk-{d}-{i}' for i in range(4)],1,H['couple'])
print('stabilized')
