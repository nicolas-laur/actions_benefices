#!/bin/bash
# rendu final par tranches de 4 s (reprend où il s'est arrêté) : bash montage/tranches.sh début fin
mkdir -p /tmp/ch; for ((a=$1;a<$2;a+=4)); do b=$((a+4)); [ $b -gt 82 ] && b=82.9; f=/tmp/ch/$(printf %02d $a).mp4; [ -f $f ] && continue
python3 montage/video.py rendu $f.t.mp4 1 $a $b && mv $f.t.mp4 $f && echo "$(date +%T) $a-$b"; done
