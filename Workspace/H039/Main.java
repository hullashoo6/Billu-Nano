package org.billu.sra39;
import android.app.Activity;
import android.os.*;
import android.widget.TextView;
import ai.onnxruntime.*;
import java.util.*;
import java.io.*;
import java.nio.*;
import java.nio.file.*;
import org.json.*;
public class Main extends Activity {
 File root; OrtEnvironment env; OrtSession enc,dec;
 float[] win=new float[512],fb=new float[128*257];
 static long ms(){return SystemClock.elapsedRealtime();}
 void put(String name,String msg){try{Files.write(new File(root,name).toPath(),msg.getBytes("UTF-8"));}catch(Exception e){throw new RuntimeException(e);}}
 public void onCreate(Bundle state){
  super.onCreate(state);root=getFilesDir();getWindow().addFlags(128);
  TextView v=new TextView(this);v.setText("Billu • Sravaani offline benchmark");setContentView(v);
  new Thread(()->{try{
   if(!new File(root,"ready").exists())return;
   long t=ms();put("stage","load");
   ByteBuffer f=ByteBuffer.wrap(Files.readAllBytes(new File(root,"filters.bin").toPath())).order(ByteOrder.LITTLE_ENDIAN);
   for(int i=56;i<456;i++)win[i]=f.getFloat();
   for(int i=0;i<fb.length;i++)fb[i]=f.getFloat();
   env=OrtEnvironment.getEnvironment();
   try(OrtSession.SessionOptions o=new OrtSession.SessionOptions()){
    o.setIntraOpNumThreads(2);o.setInterOpNumThreads(1);
    o.setMemoryPatternOptimization(false);o.setCPUArenaAllocator(false);
    enc=env.createSession(new File(root,"encoder.onnx").toString(),o);
    dec=env.createSession(new File(root,"decoder_joint.onnx").toString(),o);
   }
   put("load",Long.toString(ms()-t));
   for(int i=0;i<60;i++){
    File p=new File(root,i+".pcm");if(!p.exists())break;
    put("stage","clip "+i);byte[] b=Files.readAllBytes(p.toPath());
    long start=ms();float[][][] x=features(b);long ft=ms();
    JSONArray tokens=decode(x,b.length/320);
    long finished=ms();
    put(i+".json",new JSONObject().put("ids",tokens).put("ms",finished-start).put("feat",ft-start).put("pss",Debug.getPss()).toString());
    final int count=i+1;runOnUiThread(()->v.setText("Billu • Sravaani offline   "+count));
   }
   enc.close();dec.close();put("stage","done");
  }catch(Throwable t){put("failure",t.toString());}}).start();
 }
 static void fft(double[] a,double[] b){
  for(int i=1,j=0;i<512;i++){int k=256;for(; (j&k)!=0;k>>=1)j^=k;j^=k;if(i<j){double d=a[i];a[i]=a[j];a[j]=d;}}
  for(int m=2;m<=512;m*=2){
   double c=Math.cos(2*Math.PI/m),s=-Math.sin(2*Math.PI/m);
   for(int i=0;i<512;i+=m){double r=1,q=0;
    for(int j=i;j<i+m/2;j++){
     int k=j+m/2;double x=r*a[k]-q*b[k],y=r*b[k]+q*a[k];
     a[k]=a[j]-x;b[k]=b[j]-y;a[j]+=x;b[j]+=y;
     double nr=r*c-q*s;q=r*s+q*c;r=nr;
    }
   }
  }
 }
 float[][][] features(byte[] pcm){
  ShortBuffer src=ByteBuffer.wrap(pcm).order(ByteOrder.LITTLE_ENDIAN).asShortBuffer();
  int len=src.remaining(),n=len/160;float[] a=new float[len+512];float prev=0;
  for(int i=0;i<len;i++){float u=src.get()/32768f;a[i+256]=u-.97f*prev;prev=u;}
  float[][][] out=new float[1][128][n+1];double[] re=new double[512],im=new double[512],power=new double[257];
  for(int t=0;t<n;t++){
   Arrays.fill(im,0);for(int k=0;k<512;k++)re[k]=a[t*160+k]*win[k];
   fft(re,im);for(int k=0;k<=256;k++)power[k]=re[k]*re[k]+im[k]*im[k];
   for(int m=0;m<128;m++){double sum=0;for(int k=0;k<=256;k++)sum+=fb[m*257+k]*power[k];out[0][m][t]=(float)Math.log(sum+1.0/16777216);}
  }
  for(float[] row:out[0]){
   double avg=0,var=0;for(int i=0;i<n;i++)avg+=row[i];avg/=n;
   for(int i=0;i<n;i++)var+=(row[i]-avg)*(row[i]-avg);
   double d=Math.sqrt(var/(n-1))+1e-5;for(int i=0;i<n;i++)row[i]=(float)((row[i]-avg)/d);
  }
  return out;
 }
 OrtSession.Result run(OrtSession model,Object... args)throws Exception{
  Map<String,OnnxTensor> map=new HashMap<>();int i=0;
  try{for(String name:model.getInputNames())map.put(name,OnnxTensor.createTensor(env,args[i++]));return model.run(map);}
  finally{for(OnnxTensor t:map.values())t.close();}
 }
 JSONArray decode(float[][][] x,int n)throws Exception{
  float[][][] encoded;int length;
  try(OrtSession.Result r=run(enc,x,new long[]{n})){
   encoded=(float[][][])r.get(0).getValue();length=(int)((long[])r.get(1).getValue())[0];
  }
  float[][][] h=new float[1][1][640],c=new float[1][1][640],frame=new float[1][1024][1];
  int t=0,prev=5000,stuck=0;JSONArray out=new JSONArray();
  while(t<length){
   for(int i=0;i<1024;i++)frame[0][i][0]=encoded[0][i][t];
   try(OrtSession.Result r=run(dec,frame,new int[][]{{prev}},new int[]{1},h,c)){
    FloatBuffer y=((OnnxTensor)r.get(0)).getFloatBuffer();
    int sym=0,jump=0;
    for(int i=1;i<5001;i++)if(y.get(i)>y.get(sym))sym=i;
    for(int i=1;i<5;i++)if(y.get(5001+i)>y.get(5001+jump))jump=i;
    if(sym!=5000){out.put(sym);prev=sym;h=(float[][][])r.get(2).getValue();c=(float[][][])r.get(3).getValue();}
    else jump=Math.max(1,jump);
    if(++stuck>=10||jump>0){t+=Math.max(1,jump);stuck=0;}
   }
  }
  return out;
 }
}