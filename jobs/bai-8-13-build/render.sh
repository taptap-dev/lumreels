#!/bin/bash
set -euo pipefail
cd /workspace/lumreels
for n in 8 9 10 11 12 13; do
 p="jobs/bai-${n}-mau-166"
 while [ ! -s "$p/timeline.json" ]; do sleep 4; done
 echo "START $n"
 node templates/scenes/166/build.mjs "$p/timeline.json" "$p/scene/index.html"
 LESSON_SCENE="$p/scene/index.html" python - <<'PY'
import os
from pathlib import Path
p=Path(os.environ['LESSON_SCENE']);s=p.read_text();old='p=ease(local/.5); node.el.style.opacity=p;';assert old in s;s=s.replace(old,'p=(i===0?1:ease(local/.5)); node.el.style.opacity=p;');p.write_text(s)
PY
 VIDEOAI_FONTCHECK=0 HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium XDG_CONFIG_HOME="/workspace/lumreels/$p/config" XDG_CACHE_HOME="/workspace/lumreels/$p/cache" node engine/render.mjs "$p/scene" -o "$p/bai-${n}-mau-166.mp4" --audio "/workspace/lumreels/$p/audio.wav" >"$p/render.log" 2>&1
 echo "DONE $n"
done
