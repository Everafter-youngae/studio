"""신부 인사 — 임시 프레임 (GPT 시트의 신부 '인사' 칸이 실제로는 정면·옆·뒷모습이라 못 씀, 2026-11-28).
눈 감은 박수 프레임에서 목 위(머리·면사포 윗부분)를 3점·6점 아래로 내려 고개 숙임을 흉내 냄.
GPT 에서 정면 인사 3프레임을 받으면 tools/frames.sh 로 덮어쓰고 이 파일은 지움.  design/taste 에서: python3 tools/bride_bow_temp.py
"""
from PIL import Image
NECK=53   # 칸 안에서 목이 끝나는 줄
Image.open('bride-idle-0.png').save('bride-bow-0.png')
src=Image.open('bride-clap-1.png')
for i,d in ((1,3),(2,6)):
  out=Image.new('RGBA',src.size,(0,0,0,0))
  out.alpha_composite(src.crop((0,NECK,src.width,src.height)),(0,NECK))
  out.alpha_composite(src.crop((0,0,src.width,NECK)),(0,d))
  out.save(f'bride-bow-{i}.png')
print('bride-bow-0..2 (임시)')
