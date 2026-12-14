from replay import *
import sqlite3,tempfile
p=Path(__file__).resolve().parent
begin=[(0,'start','mic')]
cases=[
 ([],{},'NO_EVIDENCE'),([],dict(wake_observed=False),'WAKE_MISSED'),
 ([(1,'input','')],{},'INCOMPLETE_TRACE'),(begin,{},'CAPTURE_INCOMPLETE'),
 (begin+[(4,'asr_error','timeout')],{},'SPEECH_ERROR'),
 (begin+[(5,'model','DANCE'),(6,'native','CALL_CONTACT')],{},'MODEL_NATIVE_DISAGREEMENT'),
 (begin+[(4,'duplicate','')],{},'DUPLICATE_BLOCKED'),
 (begin+[(5,'input','')],dict(heard_correct=False),'ASR_MEANING_LOSS'),
 (begin+[(6,'plan','')],dict(slots_correct=False),'SLOT_MISMATCH')]
a=begin+[(45,'dispatch','OPEN_APP')]
b=a+[(50,'outcome','COMPLETED_AND_VERIFIED')]
cases.extend([(a,{},'DISPATCH_NO_RESULT'),(a,dict(expected='CALL_CONTACT'),'WRONG_DISPATCH'),(a,dict(forbid_dispatch=True),'FORBIDDEN_DISPATCH'),(b,{},'HOST_REPORTED_ONLY'),(b,dict(verified=False),'END_STATE_MISMATCH'),(b,dict(verified=True,expected='OPEN_APP'),'OBSERVED_MATCH'),(b+[(60,'history','error')],{},'HISTORY_WRITE_ERROR'),(a+[(47,'outcome','DELEGATED_TO_APPLICATION')],{},'HANDOFF_ONLY'),(a+[(47,'outcome','AWAITING_PERMISSION')],{},'PERMISSION_REQUIRED')])
for e,ref,exp in cases:assert diagnose(e,ref)==exp,exp
for bad in ['raw','v1\tV5-20M\t1\t0\tinput\tनिजी','v1\tV5-20M\t1\t0\tprivate\t123']:
 try:read([bad])
 except ValueError:continue
 raise AssertionError()
print(len(cases),'classification controls and 3 malformed input checks passed')
# SQLite contract test using the actual database definition and queries, on an isolated temporary file.
code=(p/'android/AssistantDatabase.kt').read_text(encoding='utf8')
get=lambda prefix:next(t for t in re.findall('"([^"\\n]+)"',code) if t.startswith(prefix))
with tempfile.TemporaryDirectory() as d:
 db=Path(d)/'mock.db'
 con=sqlite3.connect(db);con.execute(get('CREATE TABLE history'))
 for i in range(120):
  con.execute('insert into history(intent_id,status,at) values (?,?,?)',('audio.volume_up','COMPLETED_AND_VERIFIED',i));con.execute(get('DELETE FROM history'))
 con.commit();con.close();con=sqlite3.connect(db)
 assert [x[1] for x in con.execute('pragma table_info(history)')]==['id','intent_id','status','at']
 result=list(con.execute(get('SELECT intent_id, status')));assert len(result)==100 and result[0][-1]==119 and result[-1][-1]==20
 con.execute('delete from history');con.commit();con.close();con=sqlite3.connect(db);assert not list(con.execute(get('SELECT intent_id, status')));con.close()
print('SQLite schema, cap, newest-first, restart and clear passed')
for stage,data,expected in [('wake','screen_or_call_or_paused','WAKE_INTERRUPTED'),('model_error','unavailable','MODEL_UNAVAILABLE'),('executor','NeedPermission','PERMISSION_REQUIRED'),('permission','denied','PERMISSION_DENIED'),('picker','cancelled','PICKER_CANCELLED'),('executor','NeedPicker','PICKER_REQUIRED')]:
 assert diagnose(begin+[(10,stage,data)])==expected
example=list(report(read((p/'fixture.tsv').read_text().splitlines()),json.loads((p/'observations.json').read_text())))
assert [r['classification'] for r in example]==['WRONG_DISPATCH','SPEECH_ERROR','OBSERVED_MATCH','WAKE_MISSED']
print('Six additional stage controls and four end-to-end synthetic replay checks passed')
