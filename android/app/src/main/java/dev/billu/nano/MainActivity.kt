package dev.billu.nano
import android.app.Activity
import android.os.Bundle
import android.webkit.WebView
import java.security.MessageDigest
import android.widget.TextView

class MainActivity: Activity() {
    private var view: WebView? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            val html = assets.open("Billu.html").use { it.readBytes() }
            val digest = MessageDigest.getInstance("SHA-256").digest(html).joinToString("") { "%02x".format(it) }
            require(digest == BuildConfig.PAGE_HASH)
            val web = WebView(this)
            view=web
            web.settings.apply {
                blockNetworkLoads = true
                allowFileAccess = false
                allowContentAccess = false
                javaScriptEnabled = true
                domStorageEnabled = false
            }
            setContentView(web)
            web.loadData(android.util.Base64.encodeToString(html,android.util.Base64.NO_WRAP),"text/html","base64")
        } catch(e: Exception) {
            setContentView(TextView(this).apply { text="Billu Nano could not load." })
        }
    }
    override fun onDestroy() {view?.destroy(); view=null; super.onDestroy()}
}