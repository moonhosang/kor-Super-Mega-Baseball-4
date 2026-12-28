# Compiles tools\Installer.cs + work\payload.bin into build\SMB4_Korean_Patch.exe with the C# compiler that ships with Windows.
# The compiler stamps every build with the current time and a random module ID (MVID). Both are replaced
# with fixed values so that the same source always gives the same MD5. Nothing else is changed.
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$csc="$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
$out="$root\build\SMB4_Korean_Patch.exe"
New-Item -ItemType Directory -Force "$root\build" | Out-Null
& $csc /nologo /optimize+ /target:winexe /platform:x64 /codepage:65001 "/out:$out" "/resource:$root\work\payload.bin,payload" /r:System.Windows.Forms.dll /r:System.Drawing.dll "$root\tools\Installer.cs"
if($LASTEXITCODE -ne 0){ throw "csc failed ($LASTEXITCODE)" }
$b=[IO.File]::ReadAllBytes($out)
$pe=[BitConverter]::ToInt32($b,0x3c)
[BitConverter]::GetBytes([uint32]0x5A000000).CopyTo($b,$pe+8)                       # build time
$l1=[Text.Encoding]::GetEncoding(28591); $s=$l1.GetString($b)
$id=$l1.GetString([Reflection.Assembly]::Load($b).ManifestModule.ModuleVersionId.ToByteArray())
$p=$s.IndexOf($id,[StringComparison]::Ordinal)
if($p -lt 0 -or $s.IndexOf($id,$p+1,[StringComparison]::Ordinal) -ge 0){ throw 'module ID not found exactly once' }
$l1.GetBytes('SMB4KoreanPatch1').CopyTo($b,$p)                                     # module ID (16 bytes)
[IO.File]::WriteAllBytes($out,$b)
"csc     $((Get-Item $csc).VersionInfo.FileVersion)"
"file    $out"
"MD5     $((Get-FileHash $out -Algorithm MD5).Hash.ToLower())"
"SHA256  $((Get-FileHash $out -Algorithm SHA256).Hash.ToLower())"
