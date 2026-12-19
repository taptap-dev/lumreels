from pathlib import Path
import json
p=Path(__file__).parent
script=(p/'scene/design.js').read_text().replace('__SLIDES__',(p/'lesson.json').read_text()).replace('__CUES__',(p/'cues.json').read_text())
html=(p/'frame.html').read_text().replace('__SCRIPT__',script).replace('__HOLES__',''.join(f'<div class="hole" style="top:{80+i*151}px"></div>' for i in range(12)))
# 28 px minimum for text at 1080 wide.
html=html.replace('font-size:26px','font-size:28px').replace('font-size:27px','font-size:28px').replace(',27,C.',',28,C.').replace(',26,C.',',28,C.')
(p/'scene/index.html').write_text(html)
(p/'scene-check.js').write_text(script)
