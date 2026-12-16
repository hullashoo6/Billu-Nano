from pathlib import Path as P
import sys
base=P(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'H038-readiness'))
from audit38 import *
dest=root/'h039-private'
dest.mkdir(exist_ok=True)
import tempfile,runpy
from unittest.mock import patch
import audit38
with tempfile.TemporaryDirectory() as td:
 tmp=P(td);o=tmp/'h038-private';e=o/'evidence';e.mkdir(parents=True)
 inc=tmp/'h039-private/incoming';inc.mkdir(parents=True)
 write(e/'register.json',dict(verified=False,reviewers=[],excluded_speakers=[],excluded_households=[],revoked_consent_ids=[]))
 (o/'audio-decisions.jsonl').write_text(''.join(json.dumps(dict(id=key(str(i)),reasons=[]))+'\n' for i in range(10000)))
 data=bytes(32000);h=hashlib.sha256(data).hexdigest()
 with wave.open(str(inc/(h+'.wav')),'wb') as w:w.setparams((1,2,16000,0,'NONE',''));w.writeframes(data)
 x=dict(id=h,slot=1,evidence={},source='test',revision='1',transcript='test')
 with patch.object(audit38,'root',tmp),patch.object(audit38,'out',o),patch.object(audit38,'write',lambda p,v:write(tmp/p.name if p.parent==base else p,v)):
  for rows in [[x],[x,x],[dict(x,id=key('0'))]]:
   write(inc/'manifest.json',rows)
   runpy.run_path(str(base/'intake39.py'))
   assert j(inc.parent/'listen.json')==[]
   reasons=list(stream(inc.parent/'replacements.jsonl'))[0]['reasons']
   assert 'registry' in reasons and 'training_consent_verified' in reasons
   if len(rows)>1 or rows[0]['id']!=h:assert 'reuse' in reasons
   if rows[0]['id']!=h:assert 'pcm' in reasons
print('PASS 3 intake rejection scenarios')
