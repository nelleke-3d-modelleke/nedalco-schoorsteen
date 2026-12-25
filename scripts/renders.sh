#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 215,40 -.1 1100x1700" "spirituslaan 150,42 0 1200x1700" "voet 110,42 0 1400x1200" "kikvors 200,45 0 1200x1700" "kroon 200,38 -.15 1200x1600" "kroon_schuin 200,42 -.15 1300x1400" "schacht 200,38 -.1 1200x1600" "lucht 205,42 -.1 1500x1400" "nacht 215,40 .4 1100x1700" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
