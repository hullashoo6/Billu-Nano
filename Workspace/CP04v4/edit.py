from pathlib import Path
import difflib
a=Path.home()/'AndroidStudioProjects/HindiPhoneAssistant'
out=Path(__file__).parent
ui=a/'app/src/main/java/app/sahayak/ui'
guard=ui/'Guard.kt'
sample=ui/'SamplePanel.kt'
test=a/'app/src/test/java/app/sahayak/ui/CP44Test.kt'
def read(p):return p.read_text(encoding='utf8')
g=read(guard)
assert 'mapRoutes' not in g and not test.exists()
g=g.replace(' fun allows(',r''' private val mapRoutes=setOf("NAVIGATE","NAVIGATE_SAVED_PLACE","FIND_PLACE","FIND_NEARBY")
 private val weekday=Regex("""(?:कौन\s*सा|कोन\s*सा|क्या|kaun\s*sa|kon\s*sa)\s*(?:दिन|वार|din|vaar|day)|(?:दिन|वार)\s*(?:कौन|कोन)|तारी[ख ख़]|date|tareekh""")
 private val monthToken=Regex("""(?:^|\s)(?:जनवरी|फरवरी|फ़रवरी|मार्च|अप्रैल|मई|जून|जुलाई|अगस्त|सितंबर|सितम्बर|अक्टूबर|नवंबर|नवम्बर|दिसंबर|दिसम्बर)(?:\s|$)""")
 private val travel=Regex("""(?:^|\s)(?:रास्ता|रास्‍ता|मार्ग|दिशा|नेविगेशन|नेविगेट|जाना|जाऊं|जाऊँ|जाएं|जाएँ|जाना है|पहुँचूँ|पहुंचूं|ले चलो|route|raasta|rasta|navigate|directions|jana|jaana|jau|jaun|go to)(?:\s|$)""")
 fun allows(''').replace('तारी[ख ख़]|date|tareekh','तारीख|\\bdate\\b|tareekh')
g=g.replace('   val del=',r'''   if(intent in mapRoutes) {
       val phrase=s.replace(Regex("""[?!।,]+|\s+""")," ").trim()
       if(date.containsMatchIn(s) || weekday.containsMatchIn(phrase) ||
           monthToken.containsMatchIn(phrase) || Regex("""(?:हज़ार|हजार|[0-9०-९]{4})""").containsMatchIn(phrase)) return false
       if(intent.startsWith("NAVIGATE") && !travel.containsMatchIn(phrase)) return false
   }
   val del=''')
g=g.replace('val q=s.replace','val q=s.replace("चौदा","चौदह").replace("हज़ार","हजार").replace("फ़रवरी","फरवरी").replace').replace('कौनसा|क्या','कौनसा|कोन सा|कोनसा|क्या')
s=read(sample).replace('    if(uri!=null && bytes!=null){','    if(bytes!=null){\n       if(uri==null) info="नमूना मिटा दिया।" else')
s=s.replace('        audio=withContext(Dispatchers.IO){','''        audio=sampleBytes(consented=true) { buf ->
         withContext(Dispatchers.IO){''').replace('         val buf=ByteArray(192000)','').replace('          wave(buf)','').replace('r.release();buf.fill(0) }','r.release() }\n         }')
s=s.replace('@Composable internal fun SamplePanel()', '''// Keep ownership outside the dispatcher boundary so a cancelled return cannot orphan a WAV.
internal suspend fun sampleBytes(consented:Boolean, capture:suspend (ByteArray)->Unit):ByteArray? {
 if(!consented) return null
 val pcm=ByteArray(192000)
 return try {
    capture(pcm)
    currentCoroutineContext().ensureActive()
    wave(pcm)
 } finally { pcm.fill(0) }
}
@Composable internal fun SamplePanel()''')
s=s.replace('    consent=false\n    if(ctx','    val approved=consent\n    consent=false\n    if(ctx').replace('sampleBytes(consented=true)','sampleBytes(consented=approved)')
assert 'val approved' in s and 'wave(buf)' not in s
t=r'''package app.sahayak.ui
import org.junit.Test
import org.junit.Assert.*
import kotlinx.coroutines.*
import app.sahayak.engine.AssistantEngine
import app.sahayak.engine.intent.Everyday
import java.time.LocalDate
class CP44Test {
 @Test fun monday() {
    val engine=AssistantEngine({java.time.LocalDateTime.now()},{0L})
    for(q in listOf("चौदह दिसंबर दो हज़ार छब्बीस को कौन सा दिन है","चौदा दिसम्बर दो हजार छब्बीस को कोन सा दिन है","१४ दिसंबर २०२६ को कौनसा वार है")) {
      val fixed=requireNotNull(Guard.calendar(q))
      assertEquals("14/12/2026 को कौन सा वार पड़ेगा",fixed)
      val parsed=engine.recognize(fixed)
      assertEquals("CALENDAR_DAY",parsed.intent.name)
      assertTrue(Everyday.answer(parsed.intent,"2026 12 14",LocalDate.now())!!.contains("सोमवार"))
      assertFalse(Guard.allows(q,"NAVIGATE"))
    }
 }
 @Test fun damaged() {
    for(q in listOf("चौदह","चौदह जाना कौन सा दिन है","चौदह दिसंबर जाने का रास्ता","दो हजार छब्बीस जाना है","चौदा जाने का रास्ता कौनसा दिन","14/12/2026 रास्ता","चौदह दिसम्बर कोनसा वार")) {
       assertFalse(q,Guard.allows(q,"NAVIGATE"))
       assertTrue(Guard.conflict(q,"NAVIGATE","NAVIGATE"))
    }
    assertNull(Guard.calendar("इकतीस फरवरी 2026 को कौन सा दिन है"))
    assertNull(Guard.calendar("चौदह दिसंबर 2026 को कॉल करो"))
 }
 @Test fun travel() {
    for(q in listOf("जयपुर रेलवे स्टेशन का रास्ता दिखाओ","रास्ता दिखाओ आगरा","दिल्ली जाना है","navigate to Jaipur","घर जाने का रास्ता दिखाओ")) assertTrue(q,Guard.allows(q,"NAVIGATE"))
    assertTrue(Guard.allows("पास में अस्पताल खोजो","FIND_NEARBY"))
 }
 @Test fun declined() = runBlocking { assertNull(sampleBytes(false){error("mic")}) }
 @Test fun interrupted() = runBlocking {
    lateinit var raw:ByteArray
    val job=launch(start=CoroutineStart.UNDISPATCHED) {
        sampleBytes(true){raw=it;it.fill(11);awaitCancellation()}
        fail("unexpected export")
    }
    job.cancelAndJoin()
    assertTrue(raw.all{it==0.toByte()})
 }
 @Test fun complete() = runBlocking {
    lateinit var raw:ByteArray
    val wav=sampleBytes(true){raw=it;it.fill(9)}!!
    assertEquals(192044,wav.size)
    assertEquals(9,wav.last().toInt())
    assertTrue(raw.all{it==0.toByte()})
 }
}
'''
patch=''
for p,new in [(guard,g),(sample,s),(test,t)]:
 name=p.relative_to(a).as_posix()
 old=read(p) if p.exists() else ''
 patch+=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+name if old else '/dev/null','b/'+name))
 p.write_text(new,encoding='utf8',newline='\n')
 (out/p.name).write_text(new,encoding='utf8')
(out/'delta.patch').write_text(patch,encoding='utf8',newline='\n')
