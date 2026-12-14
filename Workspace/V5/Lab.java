import java.io.*;
import java.nio.*;
import java.nio.channels.*;
import java.text.Normalizer;
import java.util.*;
import org.json.*;
import org.vosk.*;
public class Lab {
 static String root="/data/local/tmp/billu_v5lab/";
 static String line(InputStream in)throws Exception{ByteArrayOutputStream b=new ByteArrayOutputStream();int a;while((a=in.read())!=-1&&a!=10)b.write(a);return b.toString("UTF-8");}
 static class Layer{
  int w,h;ByteBuffer map;int at;float[] scale,bias;
  Layer(ByteBuffer buf,int n,int m,boolean bi){
   w=m;h=n;map=buf;at=buf.position();buf.position(at+n*m);
   scale=new float[n];bias=new float[n];
   for(int i=0;i<n;i++)scale[i]=buf.getFloat();
   if(bi)for(int i=0;i<n;i++)bias[i]=buf.getFloat();
  }
  void add(float[] y,float[] x){
   for(int i=0;i<h;i++){float v=0;int p=at+i*w;for(int j=0;j<w;j++)v+=map.get(p+j)*x[j];y[i]+=bias[i]+v*scale[i];}
  }
 }
 static class Brain{
  int w,h;JSONObject vocab;JSONArray labels,modes;Layer E,A,R,O;
  Brain(String path)throws Exception{
   try(FileInputStream f=new FileInputStream(path)){
    FileChannel ch=f.getChannel();ByteBuffer buf=ch.map(FileChannel.MapMode.READ_ONLY,0,ch.size()).order(ByteOrder.LITTLE_ENDIAN);
    int n=0;while(buf.get(n)!=10)n++;byte[] header=new byte[n];buf.get(header);buf.get();
    JSONObject spec=new JSONObject(new String(header,"UTF-8"));w=spec.getInt("width");h=spec.getInt("hidden");vocab=spec.getJSONObject("vocab");
    JSONArray cls=spec.getJSONArray("classes");labels=cls.getJSONArray(0);modes=cls.getJSONArray(1);
    E=new Layer(buf,vocab.length()+1,w,false);A=new Layer(buf,h,w,true);R=new Layer(buf,h,h,false);
    // Bias and scale arrays follow every output row, including auxiliary heads.
    int total=0;for(int i=0;i<cls.length();i++)total+=cls.getJSONArray(i).length();
    O=new Layer(buf,total,w+h,true);if(buf.hasRemaining())throw new IOException("size");
   }
  }
  int add(float[] x,String s){int id=vocab.optInt(s,0);if(id==0)return 0;float scale=E.scale[id];for(int j=0;j<w;j++)x[j]+=scale*E.map.get(E.at+id*w+j);return 1;}
  String score(String t,Map<String,String> ctx)throws Exception{
   String[] tokens=Normalizer.normalize(t.toLowerCase(Locale.ROOT),Normalizer.Form.NFKC).replace("़","").replaceAll("[।,?!]"," ").trim().split("\\s+");
   float[][] u=new float[4][w];int[] cnt=new int[4];
   for(String k:ctx.keySet())for(int i=0;i<3;i++)cnt[0]+=add(u[0],"@"+k+"="+ctx.get(k));
   for(int i=0;i<tokens.length;i++){
    int j=4*i/tokens.length;String s=tokens[i];float[] v=u[j];
    for(int r=0;r<2;r++)cnt[j]+=add(v,"#"+s);
    if(i>0)cnt[j]+=add(v,"~"+tokens[i-1]+" "+s);
    String y="^"+s+"$";
    for(int n=3;n<=4;n++)for(int p=0;p+n<=y.length();p++)cnt[j]+=add(v,y.substring(p,p+n));
   }
   if(cnt[0]+cnt[1]+cnt[2]+cnt[3]==0)return "UNKNOWN/withhold";
   float[] z=new float[w+h],prev=new float[h];
   for(int i=0;i<4;i++){
    float norm=(float)Math.sqrt(Math.max(1,cnt[i]));
    for(int j=0;j<w;j++){u[i][j]/=norm;z[j]+=.5f*u[i][j];}
    float[] next=new float[h];A.add(next,u[i]);R.add(next,prev);
    for(int j=0;j<h;j++)next[j]=(float)Math.tanh(next[j]);prev=next;
   }
   System.arraycopy(prev,0,z,w,h);float[] out=new float[O.h];O.add(out,z);
   int k=0,m=labels.length();for(int i=1;i<labels.length();i++)if(out[i]>out[k])k=i;
   for(int i=labels.length();i<labels.length()+modes.length();i++)if(out[i]>out[m])m=i;
   return labels.getString(k)+"/"+modes.getString(m-labels.length());
  }
 }
 static String mem()throws Exception{
  StringBuilder out=new StringBuilder();try(BufferedReader r=new BufferedReader(new FileReader("/proc/self/status"))){String l;while((l=r.readLine())!=null)if(l.startsWith("VmRSS")||l.startsWith("VmHWM"))out.append(l.trim()).append(" ");}return out.toString();
 }
 public static void main(String[] args)throws Exception{
  long t=System.nanoTime();Brain b=new Brain(root+args[0]);System.out.println("loaded_ms "+(System.nanoTime()-t)/1e6);
  Session memory=new Session();String[] samples={"बत्ती जला दो न","meri photo na lena please","आज रास्ते में बहुत भीड़ है","माँ को फोन लगाना है मुझे","दोपहर ढाई बजे जगा देना","गाना चला दो","बच्चा आज स्कूल चला गया","मुझे कल सवेरे जल्दी उठना है अलार्म लगा दो"};
  Map<String,String> empty=memory.get(1);
  long[] times=new long[500];for(int i=-100;i<500;i++){long st=System.nanoTime();String p=b.score(samples[(i+104)%8],empty);if(i>=0)times[i]=System.nanoTime()-st;}
  Arrays.sort(times);System.out.println("p50_ms "+times[249]/1e6+" p95_ms "+times[474]/1e6+" "+mem());
  for(String s:samples)System.out.println("TEXT "+s+" "+b.score(s,empty));
  for(String v:new String[]{"volume","brightness"}){memory.verified(v,1);Map<String,String> c=memory.get(3000);System.out.println("MEM "+c+" "+b.score("थोड़ा और कम करो",c));if(!memory.get(31002).isEmpty())throw new Exception("stale");}
  for(String k:new String[]{"paused","idle","alarm_time","SET_ALARM","muted"}){
   memory.verified(k,100);String q=k.equals("SET_ALARM")?"नहीं आठ बजे":k.equals("alarm_time")?"सात बजे":k.equals("muted")?"फोन में आवाज नहीं":"गाना चालू कर दो";
   System.out.println("CTX "+k+" "+b.score(q,memory.get(500)));
  }
  memory.get(50000);
  if(args.length<2)return;
  String grammar=args[1].equals("limited")?new String(java.nio.file.Files.readAllBytes(java.nio.file.Paths.get(root+"grammar.json")),"UTF-8"):null;
  t=System.nanoTime();
  try(Model model=new Model(root+"asr");BufferedInputStream f=new BufferedInputStream(new FileInputStream(root+"speech.bin"))){
   System.out.println("asr_load_ms "+(System.nanoTime()-t)/1e6);
   while(true){
    String header=line(f);if(header.isEmpty())break;String[] v=header.split("\t");int length=Integer.parseInt(v[2]);byte[] pcm=new byte[length];new DataInputStream(f).readFully(pcm);
    t=System.nanoTime();StringBuilder tr=new StringBuilder();
    try(Recognizer rec=grammar==null?new Recognizer(model,16000f):new Recognizer(model,16000f,grammar)){
     for(int j=0;j<length;j+=3200){int len=Math.min(3200,length-j);if(rec.acceptWaveForm(Arrays.copyOfRange(pcm,j,j+len),len))tr.append(new JSONObject(rec.getResult()).optString("text")).append(' ');}
     tr.append(new JSONObject(rec.getFinalResult()).optString("text"));
    }
    String transcript=tr.toString().trim();
    String p=transcript.isEmpty()?"ABSTAIN":b.score(transcript,empty);
    System.out.println("HOST "+memory.check(transcript,p,50000));System.out.println("AUDIO\t"+v[0]+"\t"+v[1]+"\t"+b.score(v[0],empty)+"\t"+transcript+"\t"+p+"\t"+(System.nanoTime()-t)/1e6);
   }
   System.out.println("speech "+mem());
  }
 }
}
