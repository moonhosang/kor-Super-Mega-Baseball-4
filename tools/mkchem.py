"""팀 케미 도움말 그림(GUI_HelpChemistryJP): 영어판 픽셀 + 한글 블록. 결과: work/img_chem.npz, work/chem.json"""
import os,sys,re,json,zlib,struct,hashlib,base64
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
import mkimg as I
R=I.ROOT; A=I.B.split('gui/')[0]; PK='StaticAssetsStadiumShared'; CH='wd26rhpgit44lfdso6mww54rim'; N=662192; SZ=(1292,384)
def b32md5(d): return base64.b32encode(hashlib.md5(d).digest()).decode().lower().rstrip('=')
def main(out):
    d=zlib.decompressobj(-15).decompress(open(f'{A}{PK}.{CH}.mt','rb').read()); assert b32md5(d)==CH
    def px(n):
        q=d.index(n+b'#ClusterName'); a=d.rindex(b'RYHPX\0\0\0',0,q); e=d.find(b'RYHPX\0\0\0',q); assert struct.unpack_from('<I',d,a+80)[0]==N; return e-N
    en,jp=px(b'GUI_HelpChemistry.png'),px(b'GUI_HelpChemistryJP.png'); w,h=SZ
    src=ImageOps.flip(I.dds(d[en:en+w*h],w,h)); im=src.copy(); D=ImageDraw.Draw(im); f=ImageFont.truetype(R+'/fonts/pretendard/Pretendard-SemiBold.otf',34)
    for y,t in zip((35,98,161,223,286,349),('규율',)*2+('지능',)*4):
        D.rectangle((540,y-22,604,y+22),fill=im.getpixel((530,y))); D.text((543,y),t,font=f,fill=(255,255,255,255),anchor='lm')
    im.save(out+'/chem_ko.png'); off=0; res=[]
    while True:
        def lv(m):
            a=np.asarray(ImageOps.flip(m if m.size==(w,h) else m.resize((w,h),Image.BOX))); return I.blocks(np.pad(a,((0,-h%4),(0,-w%4),(0,0)),'edge'))
        X,Y=lv(im),lv(src); c=np.nonzero((X!=Y).any((1,2)))[0]
        if len(c): res.append((c+off,I.bc7(X[c])))
        off+=len(X)
        if w==h==1: break
        w=max(1,w//2); h=max(1,h//2)
    assert off*16==N
    idx=np.concatenate([r[0] for r in res]); dat=np.concatenate([r[1] for r in res]); b=bytearray(d); p=np.frombuffer(d[en:en+N],np.uint8).reshape(-1,16).copy(); p[idx]=dat; b[jp:jp+N]=p.tobytes(); new=b32md5(bytes(b))
    w,h=SZ; e=np.abs(np.asarray(ImageOps.flip(I.dds(p.tobytes()[:w*h],w,h))).astype(int)-np.asarray(im)); print('chem blocks',len(idx),'max err',e.max(),'new',new)
    np.savez_compressed(R+'/work/img_chem.npz',idx=idx,dat=dat); ib=open(f'{A}{PK}.mt.index','rb').read(); q=0; es=[]
    while q<len(ib): es.append(ib[q+1:q+1+ib[q]].decode()); q+=1+ib[q]
    pos=[i for i,s in enumerate(es) if CH in s]; assert len(pos)==1,'게임이 원본 상태여야 합니다'
    json.dump(dict(pos=pos[0],index_sha=hashlib.sha256(ib).hexdigest(),package=PK,chunk=CH,new=new,en=en,jp=jp,n=N),open(R+'/work/chem.json','w'))
if __name__=='__main__': main(sys.argv[1])
