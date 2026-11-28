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
python3 tools/bride_bow_temp.py   # 신부 인사는 임시 — GPT 정면 인사를 받으면 위 신부 인사 줄로 교체하고 이 줄을 지움
