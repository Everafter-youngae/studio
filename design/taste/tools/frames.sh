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
# 사회자 인사 — 마이크·큐카드를 든 채 숙이는 그림을 따로 받음(2026-11-29). 첫 장은 기준 얼굴(stabilize). 배율 = 85 / 서 있는 키 632
python3 $T src-mc-bow.png mc-bow-1.png --box 804 52 1166 665 --scale 0.1345 --colors 64 | tail -1
python3 $T src-mc-bow.png mc-bow-2.png --box 1347 103 1703 665 --scale 0.1345 --colors 64 | tail -1
f $M mc-clap-0.png  892 832  985 983 $MK;  f $M mc-clap-1.png  995 832 1085 983 $MK
# 신랑: 대기 2 · 인사 3 · 박수 2  (아래 끝 455 = 시트의 바닥 그림자 위)
f $C groom-idle-0.png  82 342 158 455 $GK;  f $C groom-idle-1.png 166 342 248 455 $GK
f $C groom-bow-0.png  308 342 388 455 $GK;  f $C groom-bow-1.png 393 342 472 455 $GK;  f $C groom-bow-2.png 478 342 555 455 $GK
f $C groom-clap-0.png 620 342 702 455 $GK;  f $C groom-clap-1.png 712 342 792 455 $GK
# 신부: 대기 2 · 인사 3 · 박수 2
f $C bride-idle-0.png  28 860 118 985 $BK;  f $C bride-idle-1.png 118 860 205 985 $BK
f $C bride-clap-0.png 440 858 520 985 $BK;  f $C bride-clap-1.png 515 858 595 985 $BK
# 축하: 신랑·신부는 손 흔들기(손 내린 미소 → 손 든 윙크), 사회자는 소개(손을 펼쳐 두 사람을 가리킴).
# GPT 의 '박수' 칸은 두 장 모두 손을 모은 채라 손이 안 보이는 박수가 됐음(사회자는 마이크를 쥔 채, 신부는 부케) — 쓰지 않음.
python3 $T $C groom-wave-0.png --box 850 340 955 455 --scale $GK --colors 64 | tail -1
python3 $T $C groom-wave-1.png --box 965 340 1062 455 --scale $GK --colors 64 | tail -1
python3 $T $M mc-intro.png --box 702 836 822 983 --scale $MK --colors 64 | tail -1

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

# 신부 손 흔들기·정면 인사 — 따로 받은 그림(2026-11-28). 배율은 각 그림의 서 있는 프레임을 신부 키 88점에 맞춘 값
python3 $T src-bride-wave.png bride-wave-0.png --box 345 50 705 600 --scale 0.1648 --colors 64 | tail -1
python3 $T src-bride-wave.png bride-wave-1.png --box 1283 50 1652 600 --scale 0.1648 --colors 64 | tail -1
python3 $T src-bride-bow.png bride-bow-0.png --box 214 63 548 587 --scale 0.1732 --colors 64 | tail -1
python3 $T src-bride-bow.png bride-bow-1.png --box 833 99 1167 587 --scale 0.1732 --colors 64 | tail -1
# 깊이 숙인 신부 — 따로 받은 정면 그림(2026-11-29). 시트의 3번째 칸은 뒤에서 본 모습에 가까웠음
python3 $T src-bride-bow-deep.png bride-bow-2.png --box 300 60 1000 1211 --height 76 --colors 64 | tail -1
# 하객 6명 × (뒷모습 · 옆얼굴 · 손뼉 벌림 · 손뼉 맞댐). 앉은 상반신만 — 칸 72×72, 기준점 = 아랫단 가운데(36,69). 0.28 — 0.40(주인공 머리 폭과 같게)은 옆얼굴·풍성한 머리 때문에 신랑·신부보다 커 보였음(2026-11-28)
python3 $T src-guests.png guest0-back.png --box 146 9 294 181 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest0-side.png --box 472 9 635 181 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest0-clap-0.png --box 817 5 971 181 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest0-clap-1.png --box 1165 5 1319 181 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest1-back.png --box 139 197 299 361 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest1-side.png --box 476 195 634 361 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest1-clap-0.png --box 808 192 979 361 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest1-clap-1.png --box 1156 192 1327 361 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest2-back.png --box 138 372 300 541 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest2-side.png --box 473 369 642 541 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest2-clap-0.png --box 807 369 981 541 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest2-clap-1.png --box 1155 369 1328 542 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest3-back.png --box 151 553 290 721 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest3-side.png --box 476 551 637 720 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest3-clap-0.png --box 816 549 970 721 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest3-clap-1.png --box 1164 549 1318 721 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest4-back.png --box 149 729 292 894 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest4-side.png --box 475 729 623 894 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest4-clap-0.png --box 820 726 968 893 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest4-clap-1.png --box 1168 727 1316 893 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest5-back.png --box 145 902 292 1080 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest5-side.png --box 468 902 630 1078 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest5-clap-0.png --box 817 901 973 1078 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1
python3 $T src-guests.png guest5-clap-1.png --box 1165 901 1320 1078 --scale 0.28 --colors 48 --cell 72 72 --anchor 36 69 | tail -1

# 축하하러 온 손님 셋 — 흰 제비(하늘색 리본) · 치즈냥이 · 하얀 비숑. 칸 40×36, 기준점 = 발 가운데(20,34).
# 크기: 제비 폭 ≈ 신랑 머리의 절반(0.155), 고양이·비숑 앉은 키 ≈ 26점(0.47)
python3 $T src-bird.png pet-bird-perch.png --box 28 58 195 165 --scale 0.155 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-bird.png pet-bird-peck.png --box 254 75 417 165 --scale 0.155 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-bird.png pet-bird-fly-0.png --box 472 9 647 160 --scale 0.155 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-bird.png pet-bird-fly-1.png --box 696 63 871 206 --scale 0.155 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-sit-0.png --box 12 11 67 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-sit-1.png --box 92 11 148 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-sit-2.png --box 174 11 227 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-walk-0.png --box 3 97 76 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-walk-1.png --box 83 97 156 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-walk-2.png --box 160 96 238 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-walk-3.png --box 242 97 316 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-cat.png pet-cat-jump.png --box 15 158 65 225 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-sit-0.png --box 13 11 66 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-sit-1.png --box 93 11 146 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-sit-2.png --box 172 11 226 72 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-down-0.png --box 11 90 67 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-down-1.png --box 91 93 147 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-down-2.png --box 171 90 227 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-down-3.png --box 251 93 307 152 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-up-0.png --box 14 170 64 232 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-up-1.png --box 94 172 144 232 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-up-2.png --box 174 170 224 232 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-run-up-3.png --box 254 172 304 232 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
python3 $T src-dog.png pet-dog-jump.png --box 11 246 67 305 --scale 0.47 --colors 32 --cell 40 36 --anchor 20 34 | tail -1
# 행진 끝 뽀뽀 — 문 앞에서 멈춰 세 장(웃음 → 마주 보며 눈 감음 → 뽀뽀). 두 사람 칸 120×96, 배율 = 88 / 서 있는 키 554 (2026-11-29)
python3 $T src-couple-kiss.png couple-kiss-0.png --box 60 70 664 645 --scale 0.159 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-kiss.png couple-kiss-1.png --box 780 70 1394 645 --scale 0.159 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 $T src-couple-kiss.png couple-kiss-2.png --box 1531 63 2118 646 --scale 0.159 --colors 64 --cell 120 96 --anchor 60 93 | tail -1
python3 tools/stabilize.py   # 끓음 없애기 — 반드시 마지막에
