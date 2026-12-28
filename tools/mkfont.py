"""Replace the CJK glyphs of the TZ/TB fonts with Hangul, in place (no size change)."""
import struct,re,sys,os,glob,collections,zlib,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS={'TZ':('TZ_TazuganeGothic','Pretendard-SemiBold.otf',35.0),'TB':('TB_TazuganeGothicBlack','Pretendard-Black.otf',35.0)}
SS=8; EM=36
# characters printed by the game code for the ja-JP locale, drawn as Korean
ALIAS={'万':'만','億':'억','年':'년','月':'월','日':'일','回':'회','表':'초','裏':'말','位':'위','、':',','。':'.'}
def ksx():
    r=[]
    for a in range(0xB0,0xC9):
        for b in range(0xA1,0xFF): r.append(bytes((a,b)).decode('euc-kr'))
    return r
def choose(freq,n):
    need=sorted(c for c in freq if '가'<=c<='힣')
    if len(need)>n: raise SystemExit(f'too many syllables {len(need)}>{n}')
    J=[collections.Counter() for _ in range(3)]
    for c in need:
        i=ord(c)-0xAC00
        for k,x in enumerate((i//588,i//28%21,i%28)): J[k][x]+=freq[c]
    def sc(c):
        i=ord(c)-0xAC00; v=1.0
        for k,x in enumerate((i//588,i//28%21,i%28)): v*=J[k][x]+1
        return v
    s=set(need); fill=sorted((c for c in ksx() if c not in s),key=sc,reverse=True)
    return sorted(s|set(fill[:n-len(s)]))
def glyph(a):
    from scipy.ndimage import distance_transform_edt as edt
    ch,path,size=a; f=_f.setdefault((path,size),ImageFont.truetype(path,int(size*SS*4))) if False else ImageFont.truetype(path,round(size*SS))
    x0,y0,x1,y1=f.getbbox(ch,anchor='ls'); adv=f.getlength(ch)/SS
    ox=int(np.floor(x0/SS)); oy=int(np.ceil(-y0/SS)); w=int(np.ceil(x1/SS))-ox; h=oy+int(np.ceil(y1/SS)); P=5
    im=Image.new('L',((w+2*P+1)*SS,(h+2*P+1)*SS))
    # pixel (P,P) centre <-> (ox,oy)
    ImageDraw.Draw(im).text(((P-ox)*SS+SS//2,(P+oy)*SS+SS//2),ch,font=f,fill=255,anchor='ls')
    b=np.asarray(im)>127; d=(edt(b)-edt(~b))/SS
    c=SS//2; d=(d[c-1::SS,c-1::SS]+d[c::SS,c::SS]+d[c-1::SS,c::SS]+d[c::SS,c-1::SS])/4
    return ch,ox,oy,w,h,adv,np.clip(127.5+32*d,0,255).astype(np.uint8)
_f={}
def locate(R,fam):
    i=R.index(f'{fam}.fgen#ClusterName'.encode()); c=R.rindex(b'RYHP',0,i); e=R.find(b'RYHP',c+4); e=len(R) if e<0 else e
    m=[c+x.start() for x in re.finditer(rb'assets/gui[^\0]*?\.mt\.stream',R[c:e])]; return m,m[0]-46*len(m)
def patch(R,key,freq,ex):
    fam,font,size=FONTS[key]; m,s=locate(R,fam); n=len(m); R=bytearray(R)
    code=[struct.unpack_from('<I',R,s+46*i)[0] for i in range(n)]; assert code==sorted(code)
    hx=[m[i]+R[m[i]:m[i]+200].index(b'#')+1 for i in range(n)]; tile=[R[h:h+32].decode() for h in hx]
    cj=[i for i,c in enumerate(code) if 0x3000<=c<0xFF00]; assert cj==list(range(cj[0],cj[-1]+1))
    T=collections.defaultdict(list); [T[t].append(i) for i,t in enumerate(tile)]; C=set(cj)
    pure=sorted(t for t,v in T.items() if all(i in C for i in v))
    have={chr(code[i]) for i in cj}; al=sorted(a for a in ALIAS if a in have)
    chars=al+choose(freq,len(cj)-len(al)); assert chars==sorted(chars)
    G={c:(c,)+g[1:] for c,g in zip(chars,ex.map(glyph,[(ALIAS.get(c,c),f'{ROOT}/fonts/pretendard/{font}',size) for c in chars],chunksize=32))}
    big=[c for c in chars]; over=len(chars)-4*len(pure); k=max(0,-(-over//5))  # k tiles use a 3x3 grid
    rare=set(sorted(chars,key=lambda c:freq.get(c,0))[:9*k]); r=[c for c in chars if c in rare]; q=[c for c in chars if c not in rare]
    pos={}; tiles={}
    def put(c,t,u,v):
        _,ox,oy,w,h,adv,im=G[c]; assert w<=36 and h<=36,(c,w,h); a=tiles.setdefault(t,np.zeros((128,128),np.uint8)); P=5
        a0=max(0,P-v);b0=max(0,P-u); sub=im[a0:,b0:]; y=v-P+a0;x=u-P+b0; sub=sub[:128-y,:128-x]; a[y:y+sub.shape[0],x:x+sub.shape[1]]=np.maximum(a[y:y+sub.shape[0],x:x+sub.shape[1]],sub); pos[c]=(t,u,v)
    for j,c in enumerate(r): put(c,pure[j//9],5+42*(j%3),5+42*(j//3%3))
    for j,c in enumerate(q): put(c,pure[k+j//4],15+64*(j%2),15+64*(j//2%2))
    for i,c in zip(cj,chars):
        _,ox,oy,w,h,adv,_im=G[c]; t,u,v=pos[c]
        rec=bytearray(R[s+46*i:s+46*i+46]); struct.pack_into('<III7f',rec,0,ord(c),0,0,u,v,w,h,ox,oy,adv) if False else None
        struct.pack_into('<I',rec,0,ord(c)); struct.pack_into('<I',rec,4,0); struct.pack_into('<7f',rec,12,u,v,w,h,ox,oy,round(adv*8)/8); rec[44]=0
        R[s+46*i:s+46*i+46]=rec; R[hx[i]:hx[i]+32]=t.encode()
    return bytes(R),{f'{fam}.fgen#{t}.mt.stream':a for t,a in tiles.items()},(len(chars),len(pure),k)
def tilefile(orig,a):
    r=zlib.decompress(orig,-15); assert len(r) in(23478,23494); c=zlib.compressobj(9,zlib.DEFLATED,-15); return c.compress(r[:-16384]+a.tobytes())+c.flush()
