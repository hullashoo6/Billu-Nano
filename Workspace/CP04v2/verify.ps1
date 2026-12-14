param([Parameter(Mandatory=$true)][string]$Serial)
$ErrorActionPreference="Stop"
$env:JAVA_HOME="C:\Program Files\Android\Android Studio\jbr"
$adb="$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$py="$HOME\Billu-Nano\.venv\Scripts\python.exe"
Set-Location "$HOME\AndroidStudioProjects\HindiPhoneAssistant"
& .\gradlew.bat --offline --console=plain -PlavaCompact=true :app:assembleDebug :app:testDebugUnitTest :app:assembleDebugAndroidTest
if($LASTEXITCODE){throw "Build failed"}
& $py -X utf8 "$PSScriptRoot\test42.py"
if($LASTEXITCODE){throw "Evidence checks failed"}
& $py -u -X utf8 "$PSScriptRoot\device.py" $adb $Serial
if($LASTEXITCODE){throw "Probe failed"}
