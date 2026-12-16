package org.billu.cp12local;
import android.app.Activity;
import android.content.Intent;
import android.os.*;
import android.speech.*;
import android.widget.TextView;
import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import org.json.*;
import org.vosk.Model;
import org.vosk.Recognizer;
public class Main extends Activity {
 TextView view; File root; SpeechRecognizer engine;
 public void onCreate(Bundle b){
  super.onCreate(b);root=getFilesDir();view=new TextView(this);view.setText("Billu offline speech test • no microphone");setContentView(view);
  getWindow().addFlags(128);
  new Thread(()->{try {run();}catch(Throwable e){put("failure",e.getClass().getSimpleName()+": "+e.getMessage());}}).start();
 }
 void put(String name,String s){try{Files.write(new File(root,name).toPath(),s.getBytes(java.nio.charset.StandardCharsets.UTF_8));}catch(Exception ignored){}}
 void run() throws Exception {
  CountDownLatch wait=new CountDownLatch(1);
  runOnUiThread(()->{
   try{
    if(!SpeechRecognizer.isOnDeviceRecognitionAvailable(this)){put("support","unavailable");wait.countDown();return;}
    engine=SpeechRecognizer.createOnDeviceSpeechRecognizer(this);
    Intent i=new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).putExtra(RecognizerIntent.EXTRA_LANGUAGE,"hi-IN").putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,"free_form").putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE,true);
    engine.checkRecognitionSupport(i,getMainExecutor(),new RecognitionSupportCallback(){
      public void onSupportResult(RecognitionSupport s){put("support","installedHindi="+s.getInstalledOnDeviceLanguages().stream().anyMatch(x->x.matches("(?i)hi([-_]in)?")));wait.countDown();}
      public void onError(int code){put("support","providerError="+code);wait.countDown();}
    });
   }catch(Throwable e){put("support",e.getClass().getSimpleName());wait.countDown();}
  });
  if(!wait.await(15,TimeUnit.SECONDS))put("support","timeout");
  runOnUiThread(()->{if(engine!=null)engine.destroy();});
  String mode=new String(Files.readAllBytes(new File(root,"mode").toPath())).trim();
  put("stage",mode+" selected "+new File(root,"0.pcm").exists());
  if("platform".equals(mode)){
   put("stage","platform check");
   if(!new String(Files.readAllBytes(new File(root,"support").toPath())).equals("installedHindi=true"))return;
   for(int i=0;i<30;i++){
    final int j=i;
    File p=new File(root,i+".pcm");if(!p.exists())break;
    final ParcelFileDescriptor fd=ParcelFileDescriptor.open(p,ParcelFileDescriptor.MODE_READ_ONLY);
    CountDownLatch end=new CountDownLatch(1);
    final long started=SystemClock.elapsedRealtime();
    runOnUiThread(()->{
     try{
      engine=SpeechRecognizer.createOnDeviceSpeechRecognizer(this);
      engine.setRecognitionListener(new RecognitionListener(){
       public void onReadyForSpeech(Bundle b){} public void onBeginningOfSpeech(){} public void onRmsChanged(float f){} public void onBufferReceived(byte[] b){} public void onEndOfSpeech(){} public void onPartialResults(Bundle b){} public void onEvent(int i,Bundle b){}
       public void onError(int e){put("platformError","error "+e);end.countDown();}
       public void onResults(Bundle b){
        try{
         ArrayList<String> list=b.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
         put("platform"+j+".json",new JSONObject().put("text",list.get(0)).put("ms",SystemClock.elapsedRealtime()-started).toString());
        }catch(Exception e){put("platformError","empty");}
        end.countDown();
       }
      });
      engine.startListening(new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
       .putExtra(RecognizerIntent.EXTRA_LANGUAGE,"hi-IN").putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,"free_form")
       .putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE,true).putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE,fd)
       .putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_CHANNEL_COUNT,1).putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_SAMPLING_RATE,16000)
       .putExtra(RecognizerIntent.EXTRA_AUDIO_SOURCE_ENCODING,android.media.AudioFormat.ENCODING_PCM_16BIT));
     }catch(Throwable e){put("platformError",e.getClass().getSimpleName());end.countDown();}
    });
    put("stage","provider pending");if(!end.await(20,TimeUnit.SECONDS))put("platformError","timeout");
    runOnUiThread(()->{if(engine!=null)engine.destroy();});fd.close();
    if(new File(root,"platformError").exists())return;
   }
   put("platform.done","done");return;
  }
  if(mode==null || !Arrays.asList("vosk","vaani").contains(mode))return;
  put("stage",mode+" loading");Model model=mode.equals("vosk")?new Model(new File(root,"model").toString()):null;
  app.sahayak.ui.Vaani v=model==null?new app.sahayak.ui.Vaani():null;
  for(int j=0;j<30;j++){
   File p=new File(root,j+".pcm"); if(!p.exists())break;
   byte[] data=Files.readAllBytes(p.toPath());long t=SystemClock.elapsedRealtime();
   String text="";
   put("stage",mode+" clip "+j);if(model!=null){
    try(Recognizer rec=new Recognizer(model,16000f)){
     for(int i=0;i<data.length;i+=8000){
      byte[] part=Arrays.copyOfRange(data,i,Math.min(i+8000,data.length));
      if(rec.acceptWaveForm(part,part.length))text+=" "+new JSONObject(rec.getResult()).optString("text");
     }
     text+=" "+new JSONObject(rec.getFinalResult()).optString("text");
    }
   }else{
    byte[] bytes=v.decode(new File(root,"vaani.bin").toString(),data,data.length);
    if(bytes!=null)text=new String(bytes,java.nio.charset.StandardCharsets.UTF_8);
   }
   JSONObject o=new JSONObject().put("text",text.trim()).put("ms",SystemClock.elapsedRealtime()-t).put("pssKB",Debug.getPss());
   put(mode+j+".json",o.toString());final int count=j+1;runOnUiThread(()->view.setText("Billu offline test • "+mode+" • "+count));
  }
  if(model!=null)model.close();
  put(mode+".done","done");
 }
}