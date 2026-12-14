from pathlib import Path as P
import shutil,hashlib
def update(file,changes):
 p=P(file);s=p.read_text(encoding='utf8')
 for a,b in changes:
  assert s.count(a)==1,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
m=P('../../Billu-Nano/V5/m20/out/brain.bin')
assert hashlib.sha256(m.read_bytes()).hexdigest()=='7cb00656d25b73cdb0bdc3d44e8dbe7bb42a5e8e3a017f6fd7172d2a8dd48ecf'
shutil.copyfile(m,'app/src/main/assets/billu_v5.bin')
update('app/build.gradle.kts',[('listOf("onnx", "glb")','listOf("onnx", "glb", "bin")'),('versionNameSuffix = "-debug"','versionNameSuffix = "-nano5-20m-debug"')])
update('app/src/main/java/app/sahayak/ui/AssistantViewModel.kt',[
('import kotlinx.coroutines.Job','''import kotlinx.coroutines.Job
import kotlinx.coroutines.async
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext'''),
('    private val engine = c.engine','''    private val engine = c.engine
    private val nano = viewModelScope.async(Dispatchers.IO) {
        try { NanoV5(app) } catch (e: Exception) {
            android.util.Log.e("BilluNano", "V5 unavailable", e)
            null
        }
    }

    // V5 selects the goal. Preserve original slots and let Android validate all actions.
    private suspend fun routeV5(input: String): String? {
        val text = engine.stripWakeWord(input).trim()
        if (engine.hasPending || _state.value.mimic || text.isBlank()) return input
        val answer = withContext(Dispatchers.Default) { nano.await()?.predict(text) } ?: return null
        val key = answer.substringBefore("/")
        val mode = answer.substringAfter("/")
        val native = engine.recognize(text)
        if (native.negated || native.intent == IntentType.STOP_CANCEL) {
            handle(engine.processStep(input))
            return null
        }
        val words = text.lowercase().split(Regex("[ ,।!?]+")).filter(String::isNotBlank)
        if (words.any { it in setOf("मत","mat","mt","नहीं","nahi","nahin","नही") } ||
            words.dropLast(1).any { it in setOf("ना","न","na") }) {
            if (key in setOf("NEED_HELP","AUDIO_PROBLEM","QUIET_COMPLAINT","LOUD_COMPLAINT"))
                say("आवाज़ में दिक्कत है या कुछ और करना है?", ExecutionStatus.USER_ACTION_REQUIRED)
            else say("मैंने कुछ नहीं किया। दोबारा बताइए।", ExecutionStatus.CANCELLED)
            return null
        }
        if (key in setOf("STOP_CANCEL","NO_ACTION","AMBIGUOUS") || mode == "withhold" ||
            (key == "UNKNOWN" && !native.recognized)) return null
        if (mode == "refuse" && native.intent != IntentType.STOP_CANCEL) return null
        if (key == "COMPOUND" || words.any { it in setOf("और","फिर","and","phir") }) return input
        if (native.recognized) {
            val pairs = listOf(setOf("VOLUME_UP","VOLUME_DOWN"),setOf("FLASHLIGHT_ON","FLASHLIGHT_OFF"),
                setOf("BRIGHTNESS_UP","BRIGHTNESS_DOWN"))
            if (pairs.any { key in it && native.intent.name in it && key != native.intent.name }) return null
            if (native.intent.name in setOf("CALL_CONTACT","CALL_NUMBER","SEND_SMS","SEND_WHATSAPP","SEND_EMAIL") &&
                key != native.intent.name && !(key.startsWith("CALL_") && native.intent.name.startsWith("CALL_"))) return null
            return input
        }
        if (mode != "candidate" || words.size > 9) return input
        val goal = when (key) {
            "FLASHLIGHT_ON" -> "टॉर्च चालू करो"
            "FLASHLIGHT_OFF" -> "टॉर्च बंद करो"
            "VOLUME_DOWN" -> "आवाज़ कम करो"
            "VOLUME_UP" -> "आवाज़ बढ़ाओ"
            "BATTERY_LEVEL" -> "बैटरी कितनी है"
            "CURRENT_TIME" -> "समय बताओ"
            "DANCE" -> "नाचो"
            "MEOW" -> "म्याऊँ करो"
            else -> return input
        }
        if (key in setOf("BATTERY_LEVEL","CURRENT_TIME","DANCE","MEOW")) return goal
        val candidate = engine.processStep(goal)
        val action = candidate.actions.singleOrNull() as? Action.Execute
        if (action != null && action.command.intent.name == key)
            handleAwait(engine.awaitConfirmation(action.command, "क्या मैं यह करूँ? $goal। हाँ या नहीं?"))
        else { engine.clearPending() }
        return null
    }'''),
('        if (handleCatTalk(t)) return',''),
('''                _state.update { it.copy(phase = Phase.PROCESSING, transcript = (it.transcript + Turn(true, t)).takeLast(40)) }
                handle(engine.processStep(t))''','''                val before = _state.value.transcript
                val routed = routeV5(t)
                if (routed == null) {
                    if (_state.value.transcript === before) {
                        addUserTurn(raw)
                        say("ठीक से समझ नहीं आया। फिर से बताइए।", ExecutionStatus.USER_ACTION_REQUIRED)
                    }
                    return@withLock
                }
                if (handleCatTalk(routed)) return@withLock
                _state.update { it.copy(phase = Phase.PROCESSING, transcript = (it.transcript + Turn(true, raw)).takeLast(40)) }
                handle(engine.processStep(routed))'''),
('        if (!executedIds.add(cmd.id))','''        if (!cmd.confirmed && cmd.intent in setOf(IntentType.CALL_CONTACT, IntentType.CALL_NUMBER,
                IntentType.SEND_SMS, IntentType.SEND_WHATSAPP, IntentType.SEND_EMAIL)) {
            handleAwait(engine.awaitConfirmation(cmd, "आपने कहा " + cmd.utterance + "। आगे बढ़ूँ? हाँ या नहीं?"))
            return false
        }
        if (!executedIds.add(cmd.id))'''),
('c.executor.execute(cmd, settings.value)','c.executor.execute(cmd, settings.value.copy(directCalling = false))')])
