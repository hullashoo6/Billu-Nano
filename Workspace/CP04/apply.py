from pathlib import Path as P
import sys,shutil,subprocess
kit=P(__file__).parent.resolve()
j=P("app/src/main/java/app/sahayak")
def save(p,s):
 p.parent.mkdir(exist_ok=True,parents=True)
 if p.exists():
  old=kit/'before'/p;old.parent.mkdir(parents=True,exist_ok=True)
  if not old.exists():shutil.copy(p,old)
 p.write_text(s,encoding='utf8',newline='\n')
def get(p):
 old=kit/'before'/p
 return (old if old.exists() else p).read_text(encoding='utf8')
def rep(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
for f in ['Trace.kt','Panels.kt']:save(j/'ui'/f,get(kit/f))
p=j/'data/AssistantDatabase.kt';s=get(p)
rep('    fun add(intentId:', '''    private val version = kotlinx.coroutines.flow.MutableStateFlow(0L)
    val revision: kotlinx.coroutines.flow.StateFlow<Long> = version
    @Synchronized fun add(intentId:''')
rep('w.insert("history"','w.insertOrThrow("history"')
rep('DESC LIMIT 100)")','DESC LIMIT 100)")\n        version.value++')
rep('fun clear() = db.writableDatabase.delete("history", null, null)','@Synchronized fun clear() = db.writableDatabase.delete("history", null, null).also { version.value++ }')
save(p,s)
p=j/'ui/Home.kt';s=get(p);i=s.index('            Text(',s.index('ModalBottomSheet(onDismissRequest = { showHistory'));k=s.index('\n        }\n    }\n}',i)
s=s[:i]+'            SavedPanel(vm, st, settings.keepHistory)'+s[k:];save(p,s)
p=j/'ui/Screens.kt';s=get(p);rep('if (BuildConfig.DEBUG) run { NavRow("डेवलपर','if (BuildConfig.DEBUG) TracePanel()\n                            if (BuildConfig.DEBUG) run { NavRow("डेवलपर');save(p,s)
p=j/'ui/NanoV5.java';s=get(p)
rep('  String score(','''  volatile float margin = Float.NaN;
  String score(''')
rep('   return labels.getString(k)', '''   float second = -Float.MAX_VALUE;
   for(int i=0;i<labels.length();i++) if(i!=k) second=Math.max(second,out[i]);
   margin=out[k]-second;
   return labels.getString(k)''')
rep(' public String predict(String t)throws Exception {',''' public float intentMargin(){return core.margin;}
 public String predict(String t)throws Exception {
   core.margin=Float.NaN;''')
save(p,s)
p=j/'ui/AssistantViewModel.kt';s=get(p)
rep('    private val pipeline = Mutex()', '''    private val pipeline = Mutex()
    private var trace = 0L
    private var capture = 0L
    private fun step(stage:String, value:String="") = Diagnostics.record(trace,stage,value)''')
rep('val ok = c.speechIn.start(false)', '''capture=Diagnostics.begin(if(voiceOnlyPopup) "popup" else "mic")
        val ok = c.speechIn.start(false)''')
rep('if (!ok) WakeWordService.resume()', 'if (!ok) { Diagnostics.record(capture,"asr_error","start"); WakeWordService.resume() }')
rep('audioStartedMs = u.createdAt','''capture=Diagnostics.begin("wake")
        Diagnostics.record(capture,"wake","accepted")
        audioStartedMs = u.createdAt''')
rep('submit(engine.bestHearing(ev.alternatives), fromVoice = true)', '''val chosen=engine.bestHearing(ev.alternatives)
                Diagnostics.record(capture,"asr","count=${ev.alternatives.size},choice=${ev.alternatives.indexOf(chosen)}",ev.alternatives)
                submit(chosen, fromVoice = true)''')
rep('is SpeechEvent.Error -> {','is SpeechEvent.Error -> {\n                Diagnostics.record(capture,"asr_error",ev.code.name)')
rep('val raw = text.trim()', '''val attempt=if(fromVoice && capture!=0L) capture else Diagnostics.begin(if(fromVoice) "voice" else "typed")
        if(fromVoice) capture=0L
        Diagnostics.record(attempt,"input","pending=${engine.hasPending},popup=$voiceOnlyPopup",listOf(text))
        val raw = text.trim()''')
rep('val before = _state.value.transcript','trace=attempt\n                val before = _state.value.transcript')
rep('val routed = routeV5(t)','val routed = routeV5(t)\n                step("route",if(routed==null) "handled_or_held" else if(routed==t) "original" else "rewrite")')
rep('val native = engine.recognize(text)','''val native = engine.recognize(text)
        if(trace!=0L) {
            val gap=nano.await()?.intentMargin()
            step("model","$key,$mode,gap=$gap")
            step("native","${native.intent.name},known=${native.recognized},negated=${native.negated}")
        }'''.replace(chr(92)+'$','$'))
rep('if (handleCatTalk(routed)) return@withLock','if (handleCatTalk(routed)) { step("character","handled");return@withLock }')
rep('if (r.duplicate) {','if (r.duplicate) { step("duplicate");')
rep('for (a in r.actions) {','for (a in r.actions) {\n            if(a is Action.Say) step("dialogue",a.kind.name)')
rep('private suspend fun execute(cmd: Command): Boolean {','''private suspend fun execute(cmd: Command): Boolean {
        if(trace!=0L) with(cmd.entities) {
            step("plan",cmd.intent.name+",confirmed="+cmd.confirmed+",person="+(contactQuery!=null)+",app="+(appQuery!=null)+",time="+(time!=null)+",body="+(text!=null)+",stream="+stream?.name+",step="+step?.name)
        }'''.replace('step("plan"','this@AssistantViewModel.step("plan"'))
rep('val outcome = c.executor.execute','step("dispatch",cmd.intent.name)\n        val outcome = c.executor.execute')
rep('return applyOutcome(cmd, outcome)','step("executor",outcome.javaClass.simpleName)\n        return applyOutcome(cmd, outcome)')
rep('if (settings.value.keepHistory && cmd.intent != IntentType.STOP_CANCEL) c.history.add(cmd.intent.id, r.status.name, System.currentTimeMillis())','''step("outcome",r.status.name)
        if(cmd.intent!=IntentType.STOP_CANCEL) {
            try {
                val stored=withContext(Dispatchers.IO) {
                    if(c.settings.current().keepHistory) {
                        c.history.add(cmd.intent.id,r.status.name,System.currentTimeMillis())
                        true
                    } else false
                }
                step("history",if(stored) "saved" else "off")
            } catch(e:android.database.SQLException) { step("history","error") }
              catch(e:java.io.IOException) { step("history","error") }
        }''')
rep('c.deleteAllData(); clearTranscript()', 'Diagnostics.log.clear(); c.deleteAllData(); clearTranscript()')
save(p,s)
p=P('app/src/test/java/app/sahayak/ui/TraceTest.kt');save(p,get(kit/'TraceTest.kt'))
print('Applied CP04')
p=j/'speech/WakeWordService.kt';s=get(p)
rep('val u = WakeUtterance()', '''val u = WakeUtterance()
                    app.sahayak.ui.Diagnostics.wake(u)''')
rep('if (my == generation && screenUsable() && !inCall() && !paused) onWake(u) else u.cancel()', '''if (my == generation && screenUsable() && !inCall() && !paused) onWake(u) else {
                            app.sahayak.ui.Diagnostics.rejected(u)
                            u.cancel()
                        }''')
save(p,s)
p=j/'ui/AssistantViewModel.kt';s=p.read_text(encoding='utf8')
rep('capture=Diagnostics.begin("wake")','capture=Diagnostics.consume(u)')
rep('private var trace = 0L','''private var trace = 0L
    private var permissionTrace = 0L
    private var pickerTrace = 0L
    private fun snapshot(cmd:Command, point:String) {
        if(trace==0L) return
        runCatching {
            val audio=getApplication<Application>().getSystemService(android.media.AudioManager::class.java)
            val levels=listOf(3,2,5,1,4).joinToString(","){ audio.getStreamVolume(it).toString() }
            step("state",point+",torch="+c.device.torchOn+",ringer="+audio.ringerMode+",levels="+levels)
        }.onFailure { step("state",point+",unavailable") }
    }'''.replace('snapshot(cmd:Command, point:String)','snapshot(point:String)'))
rep('step("dispatch",cmd.intent.name)','snapshot("before")\n        step("dispatch",cmd.intent.name)')
rep('step("outcome",r.status.name)','snapshot("after")\n        step("outcome",r.status.name)')
rep('pendingPermissionCommand = outcome.command;', 'permissionTrace=trace\n                pendingPermissionCommand = outcome.command;')
rep('pendingPicker = outcome.command to outcome.kind','pickerTrace=trace\n                pendingPicker = outcome.command to outcome.kind')
rep('val fallback = pendingPermissionFallback','val savedTrace=permissionTrace\n        val fallback = pendingPermissionFallback')
rep('when {\n                    granted ->','trace=savedTrace\n                step("permission",if(granted) "allowed" else "denied")\n                when {\n                    granted ->')
rep('val (cmd, kind) = pendingPicker ?: return','val savedTrace=pickerTrace\n        val (cmd, kind) = pendingPicker ?: return')
rep('pipeline.withLock { if (applyOutcome(cmd, c.executor.onPicked', 'pipeline.withLock { trace=savedTrace;step("picker",if(uri==null) "cancelled" else "selected"); if (applyOutcome(cmd, c.executor.onPicked')
rep('val answer = withContext(Dispatchers.Default) { nano.await()?.predict(text) } ?: return null','''step("inference")
        val answer = withContext(Dispatchers.Default) { nano.await()?.predict(text) } ?: run { step("model_error","unavailable");return null }''')
rep('private suspend fun handleAwait(r: EngineResult) {','private suspend fun handleAwait(r: EngineResult) {\n        step("dialogue","CONFIRM")')
rep('val raw = text.trim()', 'val raw = text.trim()')
save(p,s)
