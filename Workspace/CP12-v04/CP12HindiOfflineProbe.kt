package app.sahayak

import android.content.Intent
import android.os.Build
import android.speech.RecognitionSupport
import android.speech.RecognitionSupportCallback
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.util.Log
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit

/** Capability only. Never starts a microphone, requests a download or dispatches a command. */
class CP12HindiOfflineProbe {
    @Test fun installedHindiProvider() {
        assumeTrue("On-device factory requires API 31", Build.VERSION.SDK_INT >= 31)
        val inst = InstrumentationRegistry.getInstrumentation()
        val context = inst.targetContext
        assertTrue("No on-device recognizer", SpeechRecognizer.isOnDeviceRecognitionAvailable(context))
        assumeTrue("Pack enumeration requires API 33", Build.VERSION.SDK_INT >= 33)
        val done = CountDownLatch(1)
        var recognizer: SpeechRecognizer? = null
        var installed = false
        var status = "no provider callback"
        try {
            inst.runOnMainSync {
                val engine = SpeechRecognizer.createOnDeviceSpeechRecognizer(context)
                recognizer = engine
                val request = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
                    .putExtra(RecognizerIntent.EXTRA_LANGUAGE, "hi-IN")
                    .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                    .putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE, true)
                engine.checkRecognitionSupport(request, context.mainExecutor, object : RecognitionSupportCallback {
                    override fun onSupportResult(support: RecognitionSupport) {
                        installed = support.installedOnDeviceLanguages.any {
                            it.replace('_', '-').lowercase() in setOf("hi", "hi-in")
                        }
                        status = "Hindi installed = $installed"
                        done.countDown()
                    }
                    override fun onError(error: Int) {
                        status = "Provider check error $error"
                        done.countDown()
                    }
                })
            }
            assertTrue("Provider timeout", done.await(15, TimeUnit.SECONDS))
            Log.i("CP12", status)
            assertTrue(status, installed)
        } finally {
            inst.runOnMainSync { recognizer?.destroy() }
        }
    }
}