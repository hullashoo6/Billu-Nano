from get13 import *
import duckdb
db=duckdb.connect(config={'threads':2,'memory_limit':'1150MB'})
def check(name):
 m=json.loads((d/(name+'.json')).read_text())
 f=tmp/name/P(m['files'][0]['rfilename']).name
 assert hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==m['files'][0]['lfs']['sha256']
 return f.as_posix()
if (tmp/'oasst1').exists() and list((tmp/'oasst1').glob('*.parquet')):
 f=check('oasst1')
 db.execute(f"create view msgs as select * from '{f}'")
 print(db.execute("select lang,count(*) from msgs where lang='hi' group by lang").fetchall())
 pairs=db.execute("""select a.message_id,b.message_id,a.text,b.text from msgs a join msgs b on b.parent_id=a.message_id where a.lang='hi' and b.lang='hi' and a.role='prompter' and b.role='assistant' and not a.deleted and not b.deleted and length(a.text)<250 and length(b.text)<480 and regexp_matches(a.text,'[ऀ-ॿ]') and regexp_matches(b.text,'[ऀ-ॿ]') and not regexp_matches(a.text||b.text,'@|http|[0-9]{5}') order by a.message_id""").fetchall()
 print('dialogues',len(pairs))
 (tmp/'dialogue.json').write_text(json.dumps(pairs,ensure_ascii=False),encoding='utf8')
if list((tmp/'fleurs').glob('*.parquet')):
 f=check('fleurs')
 db.execute(f"create view clips as select * from '{f}'")
 print(db.execute('describe clips').fetchall())
 print(db.execute('select count(*) from clips').fetchall())
