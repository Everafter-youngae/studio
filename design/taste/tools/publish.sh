#!/bin/sh
# 시뮬레이션이 실제로 쓰는 그림만 assets/taste/v2/ 로. 저장소 루트에서: sh design/taste/tools/publish.sh
set -e
S=design/taste; O=assets/taste/v2; mkdir -p $O
for n in bg-world lectern-front door-frame door-leaf-l door-leaf-r door-opening-mask \
  mc-idle-0 mc-idle-1 mc-talk-0 mc-talk-1 mc-bow-0 mc-bow-1 mc-bow-2 mc-intro; do cp $S/$n.png $O/; done
for w in groom bride; do for k in idle-0 idle-1 bow-0 bow-1 bow-2 wave-0 wave-1 walk-up-1; do cp $S/$w-$k.png $O/; done; done
for d in down up; do for i in 0 1 2 3; do cp $S/couple-walk-$d-$i.png $O/; done; done
for g in 0 1 2 3 4 5; do for k in back side clap-0 clap-1; do cp $S/guest$g-$k.png $O/; done; done
cp $S/pet-*.png $O/
cp $S/couple-kiss-*.png $O/
ls $O | wc -l | xargs echo "assets/taste/v2:"; du -sh $O | cut -f1
