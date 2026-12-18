from vieneu import Vieneu
from pathlib import Path
import json, unicodedata, re
out = Path(__file__).resolve().parent / '25-giong'
tts = Vieneu()
text = 'Khi muốn gọi món, bạn có thể nói: I would like a cup of coffee, please. Nghĩa là: Tôi muốn một tách cà phê, làm ơn.'
(out / 'noi-dung.txt').write_text(text, encoding='utf-8')
for i, (label, name) in enumerate(tts.list_preset_voices(), 1):
    slug = unicodedata.normalize('NFKD', name.replace('đ','d').replace('Đ','D')).encode('ascii','ignore').decode().lower()
    slug = re.sub(r'[^a-z0-9]+', '-', slug).strip('-')
    path = out / f'{i:02d}-{slug}.wav'
    if path.exists(): continue
    print(f'{i:02d}/25 {name}', flush=True)
    try:
        tts.save(tts.infer(text, voice=name), str(path))
    except Exception as e:
        print(f'ERROR {name}: {e}', flush=True)
