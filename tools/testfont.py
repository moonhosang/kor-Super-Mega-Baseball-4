ROT=1
import sys,struct,collections,zlib,json,time
import numpy as np, mkfont as M, smbloc as L
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t0=time.time(); txt=open('../GLOSSARY.md',encoding='utf8').read(); fr=collections.Counter(txt)
    R0=L.inflate(open('../original/Root.mt','rb').read())
    R=R0; al={}
    with ProcessPoolExecutor(4) as ex:
        for k in('TZ','TB'): R,t,info=M.patch(R,k,fr,ex); al.update(t); print(k,info,len(t))
    print('size same',len(R)==len(R0),'time',round(time.time()-t0,1))
    old={}
    def draw(lines,scale):
        H=Image.new('L',(1500,len(lines)*62),0)
        for ln,(k,s) in enumerate(lines):
            fam=M.FONTS[k][0]; m,b=M.locate(R,fam); I={struct.unpack_from('<I',R,b+46*i)[0]:i for i in range(len(m))}
            x=10.0; base=(ln+1)*62-18
            for ch in s:
                i=I.get(ord(ch)); 
                if i is None: print('missing',ch); continue
                u,v,w,h,ox,oy,adv=struct.unpack_from('<7f',R,b+46*i+12); rot=R[b+46*i+44]
                h0=m[i]+R[m[i]:m[i]+200].index(b'#')+1; n=f'{fam}.fgen#{R[h0:h0+32].decode()}.mt.stream'
                if n in al: a=al[n]
                else:
                    if n not in old: old[n]=np.frombuffer(L.inflate(open('../original/sdf/'+n,'rb').read())[-16384:],np.uint8).reshape(128,128)
                    a=old[n]
                u,v,w,h=map(int,(u,v,w,h))
                if w and h and ch!=' ':
                    g=np.rot90(a[max(0,v-1):v+w+2,max(0,u-1):u+h+2],ROT) if rot else a[max(0,v-1):v+h+2,max(0,u-1):u+w+2]
                    im=Image.fromarray(g.copy()); arr=np.clip((np.asarray(im).astype(float)-127.5)/32*1.0+.5,0,1)*255
                    e=Image.fromarray(arr.astype(np.uint8)); H.paste(e,(round(x+ox)-1,round(base-oy)-1),e)
                x+=adv
        H.save('../work/preview.png')
    draw([('TZ','페넌트 레이스에서 끝내기 홈런! 3회말 2사 만루'),('TB','프랜차이즈 시즌 시작 (Season 2026) 볼넷 WHIP 1.05'),('TZ','박찬호 선수가 도루에 성공했습니다. 타율 .325'),('TZ','0123456789 ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz (){}!?'),('TB','슈퍼 메가 베이스볼 4 - 강철몸 헛스윙 쉽게 뛰어')],1)
