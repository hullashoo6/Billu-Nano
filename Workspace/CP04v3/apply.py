from pathlib import Path as P
import difflib
k=P(__file__).resolve().parent
p=P('app/src/main/java/app/sahayak/ui')
def edit(f,new):
 b=k/'original'/f
 if not b.exists():
  b.parent.mkdir(parents=True,exist_ok=True)
  b.write_bytes(f.read_bytes() if f.exists() else b'')
 a=b.read_text(encoding='utf8')
 t=new(a)
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(t,encoding='utf8')
 patch.extend(difflib.unified_diff(a.splitlines(True),t.splitlines(True),'a/'+f.as_posix() if a else '/dev/null','b/'+f.as_posix()))
patch=[]
edit(P('app/build.gradle.kts'),lambda s:s.replace('cp042','cp043c').replace('localeFilters +=','if (providers.gradleProperty("voicePack").orNull=="true") ignoreAssetsPattern = "model.onnx"\n            localeFilters +='))
edit(p/'Guard.kt',lambda s:(k/'Guard.kt').read_text(encoding='utf8'))
def change(s):
 s=s.replace('val text = engine.stripWakeWord(input).trim()','val text = engine.stripWakeWord(input).trim()')
 s=s.replace('        if (native.negated', '''        if (!native.negated && native.intent != IntentType.STOP_CANCEL) {
            val fixed=Guard.calendar(text)
            if(fixed!=null) {
                if(engine.recognize(fixed).intent.name=="CALENDAR_DAY") return fixed
                return null
            }
            if(native.recognized && Guard.conflict(text,key,native.intent.name)) {
                step("route","safety_hold")
                return null
            }
        }
        if (native.negated''',1)
 s=s.replace('        if (!cmd.confirmed && cmd.intent in', '''        if(!Guard.allows(cmd.utterance,cmd.intent.name)){
            step("route","dispatch_hold")
            say("कृपया एक बार साफ़ बताइए, क्या करना है?",ExecutionStatus.USER_ACTION_REQUIRED)
            return false
        }
        if (!cmd.confirmed && cmd.intent in''',1)
 return s
edit(p/'AssistantViewModel.kt',change)
def voice(s):
 s=s.replace('val cfg = OfflineTtsConfig(','''val local = File(context.filesDir,"voice43/model.onnx")
            val externalPack = context.assets.list(ASSET_DIR)?.contains("model.onnx") == false
            if(externalPack) {
                check(local.length()==63145178L)
                val tokens=File(local.parentFile,"tokens.txt")
                context.assets.open("$ASSET_DIR/tokens.txt").use { src -> tokens.outputStream().use { dst -> src.copyTo(dst) } }
            }
            val prefix=if(externalPack) local.parent!! else ASSET_DIR
            val cfg = OfflineTtsConfig(''')
 return s.replace('"$ASSET_DIR/model.onnx", tokens = "$ASSET_DIR/tokens.txt"','"$prefix/model.onnx", tokens = "$prefix/tokens.txt"').replace('assetManager = context.assets, config = cfg','assetManager = if(externalPack) null else context.assets, config = cfg')
edit(p.parent/'speech/NeuralVoice.kt',voice)
def probe(s):
 return s.replace('    val brain=','''    val voice=app.sahayak.speech.NeuralVoice(base)
    val loader=voice.javaClass.getDeclaredMethod("load").apply{isAccessible=true}
    val tts=loader.invoke(voice) as com.k2fsa.sherpa.onnx.OfflineTts
    val pcm=tts.generate("नमस्ते",0,1f).samples
    check(pcm.size>1000 && pcm.any { kotlin.math.abs(it)>0.001f })
    voice.release()
    check(!Guard.allows("फोन मत लगाना","CALL_CONTACT"))
    check(!Guard.allows("बिल्लू सात बजे अलार्म लगाओ","YOUTUBE_SEARCH"))
    check(!Guard.allows("फेसबुक ऐप फोन से निकाल दो","OPEN_APP"))
    check(!Guard.allows("20/12/2026 ko kaun sa din padega","CALL_CONTACT"))
    check(Guard.allows("माँ को कॉल कर दो ना","CALL_CONTACT"))
    check(Guard.allows("रीना को एक बार घंटी मारो","CALL_CONTACT"))
    val engine=app.sahayak.engine.AssistantEngine({ java.time.LocalDateTime.now() }, { 0L })
    val spoken=Guard.calendar(engine.stripWakeWord("बिल्लू बीस दिसंबर दो हज़ार छब्बीस को कौन सा दिन है").trim())
    check(spoken=="20/12/2026 को कौन सा वार पड़ेगा")
    val parsed=engine.recognize(requireNotNull(spoken))
    check(parsed.intent.name=="CALENDAR_DAY")
    check(app.sahayak.engine.intent.Everyday.answer(parsed.intent,"2026 12 20",java.time.LocalDate.now())?.contains("रविवार")==true)
    check(Guard.calendar("इकतीस फरवरी 2026 को कौन सा दिन है")==null)
    check(Guard.calendar("बीस दिसंबर २०२६ को कौन सा वार है") == spoken)
    check(Guard.calendar("बीस दिसंबर 2026 को कॉल करो")==null)
    val brain=''').replace('        "$id\\t$expected\\t$answer\\t$micros"','''        val raw=answer.substringBefore("/")
        val q=engine.stripWakeWord(text).trim()
        val fixed=Guard.calendar(q)
        val native=engine.recognize(fixed?:q)
        val allowed=Guard.allows(q,raw)
        val policy=if(fixed!=null && native.intent.name=="CALENDAR_DAY") "CALENDAR_DAY" else if(native.recognized && Guard.conflict(q,raw,native.intent.name)) "HOLD" else if(!allowed) "HOLD" else raw
        "$id\\t$expected\\t$answer\\t$micros\\t${native.intent.name}\\t$policy"''').replace('cp42.tsv','cp43.tsv')
edit(P('app/src/androidTest/java/app/sahayak/ui/Probe.kt'),probe)
(k/'delta.patch').write_text(''.join(patch),encoding='utf8')
