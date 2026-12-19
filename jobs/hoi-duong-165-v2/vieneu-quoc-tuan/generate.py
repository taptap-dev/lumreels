import json
from pathlib import Path
from vieneu import Vieneu
p=Path('/workspace/lumreels/jobs/hoi-duong-165-v2/vieneu-quoc-tuan')
lesson=json.loads(Path('/workspace/lumreels/jobs/hoi-duong-165/lesson.json').read_text())
v=Vieneu()
for i,scene in enumerate(lesson):
 if scene.get('vi'):
  print(i,scene['vi'],flush=True)
  v.save(v.infer(scene['vi'],voice='Quốc Tuấn'),str(p/f'{i:02}.wav'))
