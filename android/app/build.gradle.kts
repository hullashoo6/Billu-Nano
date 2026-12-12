import java.security.MessageDigest
plugins { id("com.android.application") }
val pageHash = MessageDigest.getInstance("SHA-256").digest(file("src/main/assets/Billu.html").readBytes()).joinToString("") { "%02x".format(it) }
android {
 namespace = "dev.billu.nano"
 compileSdk = 36
 buildFeatures { buildConfig = true }
 defaultConfig {
  applicationId = "dev.billu.nano"
  minSdk = 26
  targetSdk = 36
  versionCode = 1
  versionName = "0.1"
  buildConfigField("String","PAGE_HASH","\"$pageHash\"")
 }
}