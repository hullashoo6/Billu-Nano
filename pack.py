from pathlib import Path
import base64
b=Path('billu.bin').read_bytes()
h=Path('template.html').read_text(encoding='utf-8-sig').replace('ENGINE_HERE',Path('engine.js').read_text(encoding='utf-8-sig')).replace('MODEL_HERE',base64.b64encode(b).decode())
for p in ['Billu.html','android/app/src/main/assets/Billu.html']:Path(p).write_text(h,encoding='utf8')
