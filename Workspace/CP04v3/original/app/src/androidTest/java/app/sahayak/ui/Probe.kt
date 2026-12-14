package app.sahayak.ui
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Test
import org.junit.Assert.*
class Probe {
 @Test fun isolated() {
    val i=InstrumentationRegistry.getInstrumentation()
    val base=i.targetContext
    val file=java.io.File(base.cacheDir,"probe-"+java.util.UUID.randomUUID()+".db")
    val isolated=object:android.content.ContextWrapper(base){
        override fun getDatabasePath(name:String)=file
    }
    fun openTest():app.sahayak.data.AssistantDatabase {
        val db=app.sahayak.data.AssistantDatabase(isolated)
        check(db.writableDatabase.path==file.absolutePath)
        return db
    }
    try {
        openTest().use { db ->
            val h=app.sahayak.data.HistoryRepository(db)
            val n=app.sahayak.data.NotesRepository(db)
            repeat(200){ j ->
                val id=n.add("नमूना $j",j.toLong())
                check(n.last()?.id==id && n.last()?.text=="नमूना $j")
                check(n.delete(id)==1 && n.last()==null)
                h.add("TEST$j","OK",j.toLong())
                check(h.recent().first().first=="TEST$j")
            }
        }
        openTest().use { db ->
            val h=app.sahayak.data.HistoryRepository(db)
            check(h.recent().size==100 && h.recent().last().first=="TEST100")
            h.clear()
            check(h.recent().isEmpty())
        }
    } finally { android.database.sqlite.SQLiteDatabase.deleteDatabase(file) }
    val brain=NanoV5(i.targetContext)
    val rows=i.context.assets.open("cases.tsv").bufferedReader().use { it.readLines() }
    assertEquals(400,rows.size)
    val result=rows.map {
        val (id,expected,text)=it.split('\t')
        val start=System.nanoTime()
        val answer=brain.predict(text)
        val micros=(System.nanoTime()-start)/1000
        assertTrue(answer.contains("/"))
        "$id\t$expected\t$answer\t$micros"
    }
    i.targetContext.cacheDir.resolve("cp42.tsv").writeText(result.joinToString("\n"))
 }
}
