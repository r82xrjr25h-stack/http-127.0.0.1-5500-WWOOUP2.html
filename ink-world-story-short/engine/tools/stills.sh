# tools/stills.sh OUTDIR "frames" COLS WIDTH : 2-process stills + contact sheet
d=$1; IFS=, read -ra F <<< "$2"; a=""; b=""; for i in "${!F[@]}"; do if ((i%2)); then a+="${F[$i]},"; else b+="${F[$i]},"; fi; done
(PORT=${PORT:-8765} node render.mjs $d "${a%,}" ${MOD:-story} 2>&1 | grep -v 404 | tail -4) & PORT=${PORT:-8765} node render.mjs $d "${b%,}" ${MOD:-story} 2>&1 | grep -v 404 | tail -4; wait; python3 tools/sheet.py $d $d.jpg ${3:-9} ${4:-280}
