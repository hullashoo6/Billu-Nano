from paired import *
import shutil
source=work/'probe'
project=work/'pipe37'
project.mkdir(exist_ok=True)
for name in ['settings.gradle','local.properties']:
 shutil.copy2(source/name,project/name)
s=(source/'build.gradle').read_text().split('dependencies')[0].replace('org.billu.cp12local','org.billu.pipe37')
(project/'build.gradle').write_text(s)
root=project/'src/main'
java=root/'java/org/billu/pipe37/Main.java'
java.parent.mkdir(parents=True,exist_ok=True)
shutil.copy2(source/'src/main/AndroidManifest.xml',root/'AndroidManifest.xml')
s=(source/'src/main/java/org/billu/cp12local/Main.java').read_text(encoding='utf8').replace('org.billu.cp12local','org.billu.pipe37')
s=s.replace('import org.vosk.Model;','').replace('import org.vosk.Recognizer;','')
s=s[:s.index('  String mode=')]+'''
  if(!new String(Files.readAllBytes(new File(root,"support").toPath())).equals("installedHindi=true"))return;
  boolean segments=getIntent().getBooleanExtra("segments",true);
  for(int i=0;i<30;i++){
   final int j=i;
   File p=new File(root,i+".pcm");if(!p.exists())break;
   put("stage","clip "+j);
   final ParcelFileDescriptor[] pipe=ParcelFileDescriptor.createPipe();
   final CountDownLatch end=new CountDownLatch(1);
   final StringBuilder transcript=new StringBuilder();
   final long start=SystemClock.elapsedRealtime();
   final JSONObject obj=new JSONObject();
   runOnUiThread(()->{
    try{
     engine=SpeechRecognizer.createOnDeviceSpeechRecognizer(this);
     engine.setRecognitionListener(new RecognitionListener(){
      public void onReadyForSpeech(Bundle b){} public void onBeginningOfSpeech(){} public void onRmsChanged(float f){} public void onBufferReceived(byte[] b){} public void onEndOfSpeech(){} public void onPartialResults(Bundle b){} public void onEvent(int i,Bundle b){}
      void append(Bundle b){
       ArrayList<String> list=b.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
       if(list!=null && !list.isEmpty() && list.get(0)!=null)transcript.append(" ").append(list.get(0));
      }
      public void onSegmentResults(Bundle b){append(b);}
      public void onEndOfSegmentedSession(){end.countDown();}
      public void onError(int e){try{obj.put("error",e);}catch(Exception ignored){}end.countDown();}
      public void onResults(Bundle b){if(transcript.length()==0)append(b);end.countDown();}
     });
     Intent r=new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
       .putExtra(RecognizerIntent.EXTRA_LANGUAGE,"hi-IN").putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,"free_form")
       .putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE,true).putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE,pipe[0])
       .putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_CHANNEL_COUNT,1).putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_SAMPLING_RATE,16000)
       .putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_ENCODING,android.media.AudioFormat.ENCODING_PCM_16BIT);
     if(segments)r.putExtra(RecognizerIntent.EXTRA_SEGMENTED_SESSION,RecognizerIntent.EXTRA_AUDIO_SOURCE);
     engine.startListening(r);
    }catch(Exception e){put("failure",e.getClass().getSimpleName());end.countDown();}
   });
   new Thread(()->{
    try(OutputStream out=new ParcelFileDescriptor.AutoCloseOutputStream(pipe[1])){
     byte[] data=Files.readAllBytes(p.toPath());
     for(int k=0;k<data.length && end.getCount()!=0;k+=3200){
      out.write(data,k,Math.min(3200,data.length-k));
      if(getIntent().getBooleanExtra("paced",false))Thread.sleep(100);
     }
    }catch(Exception ignored){}
   }).start();
   if(!end.await(25,TimeUnit.SECONDS))obj.put("error","timeout");
   CountDownLatch closed=new CountDownLatch(1);
   runOnUiThread(()->{if(engine!=null)engine.destroy();closed.countDown();});
   closed.await(5,TimeUnit.SECONDS);
   pipe[0].close();
   obj.put("text",transcript.toString().trim()).put("ms",SystemClock.elapsedRealtime()-start);
   put("result"+j+".json",obj.toString());
   Thread.sleep(200);
  }
  put("stage","done");
 }
}
'''
java.write_text(s,encoding='utf8')
