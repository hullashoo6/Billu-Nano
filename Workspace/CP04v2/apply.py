from pathlib import Path as P
import difflib
k=P(__file__).resolve().parent
p=P('app/src/main/java/app/sahayak/ui')
def edit(f,new):
 b=k/'original'/f
 if not b.exists():
  b.parent.mkdir(parents=True,exist_ok=True)
  b.write_bytes(f.read_bytes() if f.exists() else b'')
 a=b.read_text(encoding='utf8')
 t=new(a)
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(t,encoding='utf8')
 patch.extend(difflib.unified_diff(a.splitlines(True),t.splitlines(True),'a/'+f.as_posix() if a else '/dev/null','b/'+f.as_posix()))
patch=[]
edit(P('app/build.gradle.kts'),lambda s:s.replace('android {','val lavaCompact = providers.gradleProperty("lavaCompact").orNull == "true"\nandroid {',1).replace('versionNameSuffix = "-nano5-20m-debug"','versionNameSuffix = if (lavaCompact) "-nano5-20m-cp042" else "-nano5-20m-debug"\n            if (lavaCompact) ndk { abiFilters += "arm64-v8a" }').replace('    packaging {','    packaging {\n        if (lavaCompact) jniLibs.useLegacyPackaging = true'))
edit(p/'Panels.kt',lambda s:s.replace('fun TracePanel() {','fun TracePanel() {\n    if (app.sahayak.BuildConfig.DEBUG) SamplePanel()'))
for n,f in [('SamplePanel.kt',p/'SamplePanel.kt'),('Probe.kt',P('app/src/androidTest/java/app/sahayak/ui/Probe.kt')),('cases.tsv',P('app/src/androidTest/assets/cases.tsv'))]:
 edit(f,lambda s:(k/n).read_text(encoding='utf8'))
(k/'delta.patch').write_text(''.join(patch),encoding='utf8')
