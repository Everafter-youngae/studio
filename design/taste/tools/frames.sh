#!/bin/sh
# GPT 시트 → 동작 프레임 전부. 배율은 각 인물의 대기 프레임에서 정한 값으로 고정(숙이면 작아지는 게 맞음).
# design/taste 에서: sh tools/frames.sh
set -e
T=tools/sprite.py; M=src-mc-sheet.png; C=src-couple-sheet.png
MK=0.6343; GK=0.7963; BK=0.7586
f(){ python3 $T $1 $2 --box $3 $4 $5 $6 --scale $7 --colors 64 | sed -n 's/^\(.*png\) figure \(.*\) colors.*/\1 \2/p'; }
# 사회자: 대기 2 · 말하기 2 · 인사 3 · 박수 2
f $M mc-idle-0.png  684 566  790 714 $MK;  f $M mc-idle-1.png  784 566  890 714 $MK
f $M mc-talk-0.png  920 563 1012 710 $MK;  f $M mc-talk-1.png 1022 563 1118 710 $MK
f $M mc-bow-0.png  1165 563 1258 708 $MK;  f $M mc-bow-1.png  1268 575 1358 708 $MK;  f $M mc-bow-2.png 1375 580 1472 708 $MK
f $M mc-clap-0.png  892 832  985 983 $MK;  f $M mc-clap-1.png  995 832 1085 983 $MK
# 신랑: 대기 2 · 인사 3 · 박수 2  (아래 끝 455 = 시트의 바닥 그림자 위)
f $C groom-idle-0.png  82 342 158 455 $GK;  f $C groom-idle-1.png 166 342 248 455 $GK
f $C groom-bow-0.png  308 342 388 455 $GK;  f $C groom-bow-1.png 393 342 472 455 $GK;  f $C groom-bow-2.png 478 342 555 455 $GK
f $C groom-clap-0.png 620 342 702 455 $GK;  f $C groom-clap-1.png 712 342 792 455 $GK
# 신부: 대기 2 · 인사 3 · 박수 2
f $C bride-idle-0.png  28 860 118 985 $BK;  f $C bride-idle-1.png 118 860 205 985 $BK
f $C bride-bow-0.png  220 858 300 985 $BK;  f $C bride-bow-1.png 295 858 366 985 $BK;  f $C bride-bow-2.png 358 858 436 985 $BK
f $C bride-clap-0.png 440 858 520 985 $BK;  f $C bride-clap-1.png 515 858 595 985 $BK
# 축하: 신랑·신부는 손 흔들기(손 내린 미소 → 손 든 윙크), 사회자는 소개(손을 펼쳐 두 사람을 가리킴).
# GPT 의 '박수' 칸은 두 장 모두 손을 모은 채라 손이 안 보이는 박수가 됐음(사회자는 마이크를 쥔 채, 신부는 부케) — 쓰지 않음.
python3 $T $C groom-wave-0.png --box 870 340 930 455 --scale $GK --colors 64 | tail -1
python3 $T $C groom-wave-1.png --box 965 340 1062 455 --scale $GK --colors 64 | tail -1
python3 $T $C bride-wave-0.png --box 615 858 695 988 --scale $BK --colors 64 | tail -1
python3 $T $C bride-wave-1.png --box 697 858 778 988 --scale $BK --colors 64 | tail -1
python3 $T $M mc-intro.png --box 702 836 822 983 --scale $MK --colors 64 | tail -1
python3 tools/bride_bow_temp.py   # 신부 인사는 임시 — GPT 정면 인사를 받으면 위 신부 인사 줄로 교체하고 이 줄을 지움

# 걷기 — 정면(↓ 행진)·뒷모습(↑ 입장) 4프레임씩. 이미 바탕을 지운 PNG(Codex 출력)를 그대로 받음.
# 두 사람 칸은 120×96(기준점 60,93). 뒷모습도 신랑이 왼쪽(뒤집지 않음): 제자리에서 돌아서도
# 화면상 좌우는 그대로이기 때문. 배율은 각 시트의 두 발 모은 정면 프레임을 대기 키에 맞춘 값.
python3 $T src-groom-walk.png groom-walk-down-0.png --box 44 23 275 423 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-down-1.png --box 364 23 594 423 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-down-2.png --box 683 23 916 423 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-down-3.png --box 1003 23 1235 423 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-up-0.png --box 44 467 275 871 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-up-1.png --box 364 467 594 871 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-up-2.png --box 683 467 916 871 --scale 0.2263 --colors 64 | tail -1
python3 $T src-groom-walk.png groom-walk-up-3.png --box 1003 467 1235 871 --scale 0.2263 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-down-0.png --box 22 31 296 423 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-down-1.png --box 343 31 616 423 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-down-2.png --box 666 31 933 423 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-down-3.png --box 985 31 1253 423 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-up-0.png --box 22 461 296 871 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-up-1.png --box 343 461 616 871 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-up-2.png --box 666 461 933 871 --scale 0.2372 --colors 64 | tail -1
python3 $T src-bride-walk.png bride-walk-up-3.png --box 985 461 1253 871 --scale 0.2372 --colors 64 | tail -1
python3 $T src-couple-walk.png couple-walk-down-0.png --box 17 22 462 423 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-down-1.png --box 498 22 941 423 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-down-2.png --box 976 22 1422 423 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-down-3.png --box 1458 22 1901 423 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-up-0.png --box 17 470 462 871 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-up-1.png --box 498 470 941 871 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-up-2.png --box 976 470 1422 871 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-walk.png couple-walk-up-3.png --box 1458 470 1901 871 --scale 0.2347 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 tools/stabilize.py   # 끓음 없애기 — 반드시 마지막에
