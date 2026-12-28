"""Build payload + installer. python -X utf8 tools/build.py"""
import json,struct,collections,io,zlib,hashlib,os,sys,glob,subprocess
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mkfont as M, smbloc as L, qa
from concurrent.futures import ProcessPoolExecutor
R=M.ROOT
def texts():
    A=json.load(open(R+'/work/all.json',encoding='utf8')); items=json.load(open(R+'/work/items.json',encoding='utf8')); K={}
    ko={}
    for n in range(1,len(glob.glob(R+'/work/chunk*.txt'))+1): ko.update(qa.load(n))
    if os.path.exists(R+'/work/fix.json'): ko.update({int(k):v for k,v in json.load(open(R+'/work/fix.json',encoding='utf8')).items()})
    miss=[i['id'] for i in items if i['id'] not in ko]
    for i in items:
        for k in i['keys']: K[k]=ko.get(i['id'],i['en'])
    if os.path.exists(R+'/work/keyfix.json'): K.update(json.load(open(R+'/work/keyfix.json',encoding='utf8')))   # 같은 원문이라도 화면마다 다른 번역
    return A,K,miss
def main():
    A,K,miss=texts(); print('missing translations',len(miss))
    fr=collections.Counter(''.join(K.values())); print('distinct hangul',sum('가'<=c<='힣' for c in fr))
    root=open(R+'/original/Root.mt','rb').read(); r0=L.inflate(root); r=r0; tiles={}
    with ProcessPoolExecutor(4) as ex:
        for k in('TZ','TB'): r,t,info=M.patch(r,k,fr,ex); tiles.update(t); print(k,info)
    assert len(r)==len(r0)
    a=np.frombuffer(r0,np.uint8); b=np.frombuffer(r,np.uint8); d=np.nonzero(a!=b)[0]; cut=np.nonzero(np.diff(d)>16)[0]
    runs=[(int(s[0]),int(s[-1])+1) for s in np.split(d,cut+1)]
    ja=open(R+'/original/localization.ja-JP.mt','rb').read(); en=open(R+'/original/localization.en-US.mt','rb').read()
    # QA: every character must exist in both fonts (English fallback texts excluded)
    codes=[]
    for k in('TZ','TB'):
        m,s=M.locate(r,M.FONTS[k][0]); codes.append({struct.unpack_from('<I',r,s+46*i)[0] for i in range(len(m))})
    bad=collections.Counter(c for v in K.values() for c in v if ord(c) not in codes[0]&codes[1]|{10}); print('chars not in font',bad)
    o=io.BytesIO(); w=o.write
    def S(x): x=x if isinstance(x,bytes) else x.encode('utf8'); w(struct.pack('<i',len(x))); w(x)
    for f in(root,ja,en): S(hashlib.sha256(f).hexdigest())
    w(struct.pack('<i',len(A)))
    for k,e,j in A:
        if k in K: w(b'\1'); S(K[k])
        else: w(b'\0')         # installer copies the user's own English text (legal documents, blanks)
    w(struct.pack('<i',len(runs)))
    for s,e in runs: w(struct.pack('<i',s)); S(r[s:e])
    w(struct.pack('<i',len(tiles)))
    for n,t in sorted(tiles.items()): S(n); S(t.tobytes())
    im=[('QuickReferenceJP/Steam/QuickReferenceKBM','kbm'),('QuickReferenceJP/XBone/QuickReference','xb'),('NewsScreen/GUI_NewsItemJP','nw')]
    w(struct.pack('<i',len(im)))
    for p,n in im: z=np.load(R+f'/work/img_{n}.npz'); S(p+'.agx.mt.stream'); S(z['idx'].astype('<i4').tobytes()); S(z['dat'].tobytes())
    ch=json.load(open(R+'/work/chem.json')); z=np.load(R+'/work/img_chem.npz')
    for s in(ch['package'],ch['chunk'],ch['new']): S(s)
    w(struct.pack('<3i',ch['en'],ch['jp'],ch['n'])); S(z['idx'].astype('<i4').tobytes()); S(z['dat'].tobytes())
    raw=o.getvalue(); c=L.deflate(raw); open(R+'/work/payload.bin','wb').write(c); print('payload',len(raw),'->',len(c),'runs',len(runs))
    vals=[K.get(k,e) for k,e,j in A]; exp=L.build(L.inflate(ja),vals)
    open(R+'/work/expect.json','w').write(json.dumps({'loc':hashlib.sha256(exp).hexdigest(),'root':hashlib.sha256(r).hexdigest()}))
    csc=os.environ['WINDIR']+'/Microsoft.NET/Framework64/v4.0.30319/csc.exe'; out=R+'/dist/SMB4_Korean_Patch.exe'
    p=subprocess.run([csc,'/nologo','/optimize+','/target:winexe','/platform:x64','/codepage:65001','/out:'+out.replace('/','\\'),'/resource:'+(R+'/work/payload.bin').replace('/','\\')+',payload','/r:System.Windows.Forms.dll','/r:System.Drawing.dll',(R+'/tools/Installer.cs').replace('/','\\')],capture_output=True); print(p.returncode,p.stdout.decode('cp949','replace')[-1500:]); print('exe',os.path.getsize(out))
if __name__=='__main__': main()
