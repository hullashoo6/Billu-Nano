"""Private local review. No networking, action dispatch, automatic sign-off or training."""
from audit38 import *
import sqlite3,tkinter as tk,winsound
from tkinter import ttk,messagebox
def connect(path):
 db=sqlite3.connect(path)
 db.execute("""CREATE TABLE IF NOT EXISTS verdict(kind text, item text, reviewer text, disposition text, note text, created text default CURRENT_TIMESTAMP, primary key(kind,item,reviewer))""")
 return db
def save(db,kind,item,code,status,note):
 if not re.fullmatch('[A-Z][A-Z0-9_-]{2,15}',code):raise ValueError('Use an assigned reviewer code, e.g. REV05.')
 if status not in ('clear','uncertain','reject') or not note.strip():raise ValueError('Choose a rating and enter an independent note.')
 if status=='clear' and kind=='audio' and len(note.strip())<2:raise ValueError('Enter a transcript.')
 with db:
  if db.execute('select count(*) from verdict where kind=? and item=?',(kind,item)).fetchone()[0]>=2:raise ValueError('Two reviews already recorded.')
  db.execute('insert into verdict(kind,item,reviewer,disposition,note) values(?,?,?,?,?)',(kind,item,code,status,note.strip()))
def summarize(db):
 counts=C.Counter()
 for k,i,n,d,t in db.execute('select kind,item,count(*),count(distinct disposition),count(distinct note) from verdict group by kind,item'):
  counts[(k,'one' if n==1 else 'adjudicate' if d>1 or t>1 else 'two_matching')]+=1
 return counts
class Desk:
 def __init__(self,win,db):
  self.db=db;self.win=win
  win.title('Billu • स्थानीय समीक्षा   |   Private review')
  win.geometry('850x660')
  win.configure(bg='#f6f4ef')
  win.option_add('*Font','{Nirmala UI} 12')
  p=ttk.Frame(win,padding=22);p.pack(fill='both',expand=True)
  ttk.Label(p,text='बिल्लू    /    स्वतंत्र समीक्षा',font=('Nirmala UI',21,'bold')).pack(anchor='w')
  ttk.Label(p,text='Authorized reviewers only. Use a code. No names, numbers or private details.').pack(anchor='w')
  bar=ttk.Frame(p);bar.pack(fill='x',pady=10)
  self.code=ttk.Entry(bar,width=17);self.code.pack(side='left')
  self.kind=ttk.Combobox(bar,state='readonly',values=['audio','text','device'],width=14);self.kind.current(0);self.kind.pack(side='left',padx=10)
  ttk.Button(bar,text='Start / Resume',command=self.start).pack(side='left')
  self.label=ttk.Label(p,wraplength=760);self.label.pack(anchor='w')
  self.card=tk.Text(p,height=5,wrap='word',font=('Nirmala UI',14),state='disabled');self.card.pack(fill='x',pady=10)
  self.play=ttk.Button(p,text='सुनें  /  Play locally',command=self.listen,state='disabled');self.play.pack(anchor='w')
  self.note=tk.Text(p,height=4,wrap='word');self.note.pack(fill='x',pady=10)
  self.status=tk.StringVar(value='')
  bar=ttk.Frame(p);bar.pack(fill='x')
  for tag,caption in [('clear','Clear'),('uncertain','Needs review'),('reject','Reject / sensitive')]:
   ttk.Radiobutton(bar,text=caption,variable=self.status,value=tag).pack(side='left',padx=5)
  ttk.Button(bar,text='Save and next',command=self.record).pack(side='right')
  ttk.Label(p,text='Every rating is provisional. No recording is released or approved by this tool.',wraplength=730).pack(anchor='w',pady=12)
  self.item=None
  win.protocol('WM_DELETE_WINDOW',self.close)
 def close(self):
  winsound.PlaySound(None,0);self.db.close();self.win.destroy()
 def start(self):
  code=self.code.get().strip().upper()
  if not re.fullmatch('[A-Z][A-Z0-9_-]{2,15}',code):return messagebox.showwarning('Reviewer','Enter your assigned reviewer code.')
  self.who=code;self.mode=self.kind.get()
  if self.mode=='audio':rows=[(h,'पहले सुनें। जो सुनाई दिया वही लिखें। Flag bystanders, uncertain language or sensitive content without transcribing personal details.') for h in j(out/'listen.json')]
  elif self.mode=='text':rows=[(r['id'],json.dumps(r['inputs'],ensure_ascii=False)) for r in stream(out/'text-blind.jsonl')]
  else:rows=[(r['ID'],json.dumps(r,ensure_ascii=False)) for r in stream(out/'device-blind.jsonl')]
  skip={i for i, in self.db.execute('select item from verdict where kind=? group by item having count(*)>=2 or max(reviewer=?)=1',(self.mode,code))}
  self.rows=[r for r in rows if r[0] not in skip][::-1];self.next()
 def next(self):
  winsound.PlaySound(None,0)
  self.item=None;self.status.set('');self.note.delete('1.0','end');self.heard=False
  self.play.configure(state='disabled')
  self.card.configure(state='normal');self.card.delete('1.0','end')
  if self.rows:
   self.item,line=self.rows.pop()
   if self.mode=='audio':self.play.configure(state='normal')
   self.card.insert('1.0',line)
   helptext={'audio':'Write what you hear.','text':'Describe intent, polarity, target, naturalness and safe response.','device':'Plan the expected outcome and forbidden actions. Do not execute.'}
   self.label.configure(text=f'{self.who}   •   {self.mode}   •   {len(self.rows)+1} left. '+helptext[self.mode])
  else:self.label.configure(text='Queue complete for this reviewer.')
  self.card.configure(state='disabled')
 def listen(self):
  if self.mode!='audio' or not self.item:return
  if not re.fullmatch('[0-9a-f]{64}',self.item):raise ValueError('Invalid clip')
  path=audio/(self.item+'.wav')
  with wave.open(str(path),'rb') as w:
   if hashlib.sha256(w.readframes(w.getnframes())).hexdigest()!=self.item:raise ValueError('Audio changed')
  winsound.PlaySound(str(path),winsound.SND_FILENAME|winsound.SND_NODEFAULT|winsound.SND_ASYNC);self.heard=True
 def record(self):
  if not self.item:return
  try:
   if self.who!=self.code.get().strip().upper() or self.mode!=self.kind.get():raise ValueError('Press Start / Resume after changing reviewer or task.')
   if self.mode=='audio' and not self.heard:raise ValueError('Play the clip first.')
   save(self.db,self.mode,self.item,self.who,self.status.get(),self.note.get('1.0','end'))
   self.next()
  except (ValueError,sqlite3.IntegrityError) as e:messagebox.showwarning('Check review',str(e))
if __name__=='__main__':
 win=tk.Tk();Desk(win,connect(out/'reviews.sqlite'));win.mainloop()
