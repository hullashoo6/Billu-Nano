from pathlib import Path as P
import base64
P('Billu-V6-Tester.html').write_text(P('demo.html').read_text(encoding='utf8').replace('ENCODER_JS',P('encoder.js').read_text(encoding='utf8')).replace('WEIGHTS_HERE',base64.b64encode(P('m20.bin').read_bytes()).decode()),encoding='utf8')
