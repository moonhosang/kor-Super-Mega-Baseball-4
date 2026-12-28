"""build/의 exe로 dist/와 zip을 만들고 README.md, 사용법.html의 해시를 실제 값으로 채운다. python -X utf8 tools/release.py"""
import os,re,hashlib,shutil,subprocess,zipfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); Z='SMB4_Korean_Patch_v1.0.zip'
def h(p): b=open(p,'rb').read(); return hashlib.md5(b).hexdigest(),hashlib.sha256(b).hexdigest()
def fill(p,name,f):
    t=open(p,encoding='utf8').read()
    for i,k in enumerate(('md5','sha256')):
        t,n=re.subn(rf'(<!--{name}:{k}-->).*?(<!--/-->)',lambda m:m[1]+f'<code>{h(f)[i]}</code>'+m[2],t); assert n>=1,(p,name,k)
    open(p,'w',encoding='utf8',newline='\n').write(t)
shutil.copyfile('build/SMB4_Korean_Patch.exe','dist/SMB4_Korean_Patch.exe')
for n,f in(('exe','dist/SMB4_Korean_Patch.exe'),('src','tools/Installer.cs'),('payload','work/payload.bin')):
    for p in('README.md','dist/사용법.html'): fill(p,n,f)
shutil.copyfile('dist/사용법.html','사용법.html')
subprocess.run(['powershell','-NoProfile','-Command',f"Compress-Archive -Force -Path '{R}/dist/*' -DestinationPath '{R}/{Z}'"],check=True)
z=zipfile.ZipFile(Z); assert z.testzip() is None and sorted(z.namelist())==sorted(os.listdir('dist')) and all(z.read(n)==open('dist/'+n,'rb').read() for n in z.namelist())
fill('README.md','zip',Z)
for f in(Z,'dist/SMB4_Korean_Patch.exe','tools/Installer.cs','work/payload.bin'): print(f,*h(f))
