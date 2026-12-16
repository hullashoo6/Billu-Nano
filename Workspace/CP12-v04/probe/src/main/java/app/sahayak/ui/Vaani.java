package app.sahayak.ui;
public class Vaani {
 static { System.loadLibrary("billuvaani"); }
 public native byte[] decode(String path,byte[] pcm,int len);
}