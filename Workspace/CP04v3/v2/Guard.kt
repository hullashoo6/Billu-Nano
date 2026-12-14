package app.sahayak.ui
object Guard {
 private val question=Regex("""(\d{1,2}/\d{1,2}/\d{4})\s+(ko|को)\s+(kaun sa|konsa|कौन सा|कौनसा)\s+(din|वार|दिन|vaar|war)(\s+(padega|पड़ेगा|है|hai))?[?।!]*""")
 fun calendar(t:String):String? {
    val m=question.matchEntire(t.lowercase().trim()) ?: return null
    return m.groupValues[1]+" को कौन सा वार पड़ेगा"
 }
 private val removal=Regex("""(?:^|\s)(?:uninstall|delete|dlete|डिलीट|अनइंस्टॉल|अनइंस्टाल|मिटा\S*|हटा\S*|hata\S*|hta\S*)(?:[\s।?!,]|$)""")
 private val call=Regex("""(?:^|\s)(?:call|कॉल|फोन|फ़ोन|phn|phone|fon|fone|ghanti maro|घंटी मारो|घण्टी मारो|घंटी दे|घुमा|ghuma|बात|baat|नंबर|number|ring|डायल|dial)(?:[\s।?!,]|$)""")
 private val date=Regex("""\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}|(?:कौन सा वार|कौन सा दिन|kaun sa din|तारीख|तारीख़|tareekh)""")
 fun allows(input:String,intent:String):Boolean {
   val s=input.lowercase().trim()
   val del=removal.containsMatchIn(s) || (Regex("""(?:^|\s)(?:app|ऐप|एप)(?:\s|$)""").containsMatchIn(s) && Regex("""(?:निकाल|nikal|उड़ा|उडा|uda do)""").containsMatchIn(s))
   val alarm=Regex("""(?:^|\s)(?:alarm|alaram|अलार्म|अलारम|जगा|उठा|uthna|jga|jaga|timer|टाइमर)(?:\s|$)""").containsMatchIn(s)
   if(alarm && (intent.endsWith("_SEARCH") || intent.startsWith("CALL_") || intent.startsWith("SEND_"))) return false
   if(del && intent=="OPEN_SETTINGS") return false
   if(calendar(s)!=null) return intent=="CALENDAR_DAY"
   if(intent.startsWith("CALL_")) return !Regex("""(?:^|\s)(?:मत|mat|नहीं|nahi|nahin|mt|नही|बिना|whatsapp|मैसेज|message|sms|एसएमएस)(?:[ ,।?!]|$)""").containsMatchIn(s) && !del && !date.containsMatchIn(s) && call.containsMatchIn(s)
   if(intent.startsWith("SEND_")) return !del && !date.containsMatchIn(s)
   if(intent=="UNINSTALL_APP") return del
   if(del && intent in setOf("OPEN_APP","CLOSE_APP","DESCRIBE_APP","CALENDAR_OPEN","OPEN_CALENDAR","YOUTUBE_SEARCH","WEB_SEARCH","OPEN_CAMERA","OPEN_GALLERY")) return false
   return true
 }
 fun conflict(s:String,key:String,native:String):Boolean {
    if(!allows(s,native)) return true
    if(key==native || (key.startsWith("CALL_") && native.startsWith("CALL_"))) return false
    return listOf(key,native).any{ it.startsWith("CALL_") || it.startsWith("SEND_") || it.startsWith("DELETE_") || it=="UNINSTALL_APP" } ||
      (native.endsWith("_SEARCH") && key in setOf("SET_ALARM","START_TIMER","OPEN_APP")) ||
      (key=="OPEN_APP" && native.contains("SETTING"))
 }
}
