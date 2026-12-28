"""Reader/writer for SMB4 localization.*.mt"""
import struct,zlib
ENT=0x9a5
def vi(b,p):
    v=s=0
    while 1:
        c=b[p];p+=1;v|=(c&127)<<s;s+=7
        if c<128:return v,p
def ev(v):
    o=bytearray()
    while v>127:o.append(v&127|128);v>>=7
    o.append(v);return bytes(o)
def parse(d):
    n,_,osz,asz=struct.unpack_from('<4I',d,0x929); afs=struct.unpack_from('<I',d,0x14)[0]; tot=struct.unpack_from('<I',d,0x38)[0]
    fx=ENT+tot; pool=ENT+osz; p=fx+27; K=[];V=[]
    for _ in range(n): x,p=vi(d,p);K.append(x)
    mid=d[p:p+2]; p+=2
    for _ in range(n): x,p=vi(d,p);V.append(x)
    P=d[pool:pool+asz]; s=lambda o:P[o:P.index(b'\0',o)].decode('utf8')
    return dict(n=n,osz=osz,asz=asz,afs=afs,tot=tot,fx=fx,pool=pool,K=K,V=V,mid=mid,tail=d[p:],keys=[s(o) for o in K],vals=[s(o) for o in V],hashes=[struct.unpack_from('<I',d,ENT+6*i)[0] for i in range(n)])
def build(d,vals):
    """Rebuild container d (raw) with new value strings; keys kept. Pool sorted, 2-byte aligned like the original."""
    r=parse(d); n=r['n']; assert len(vals)==n
    P=bytearray(); off={}
    for s in sorted({x.encode('utf8') for x in r['keys']+list(vals)}):
        off[s]=len(P); P+=s+b'\0'
        if len(P)&1:P+=b'\0'
    asz0=r['asz']; between=d[r['pool']+asz0:r['fx']]
    # arrays size keeps 4-byte alignment of the original layout
    while (len(P)-asz0)%8:P+=b'\0'
    tbl=b''.join(ev(off[k.encode('utf8')]) for k in r['keys'])+r['mid']+b''.join(ev(off[v.encode('utf8')]) for v in vals)
    old=len(b''.join(map(ev,r['K'])))+2+len(b''.join(map(ev,r['V'])))
    o=bytearray(d[:r['pool']])+P+between+d[r['fx']:r['fx']+27]+tbl+r['tail']
    delta=len(P)-asz0
    struct.pack_into('<I',o,0x14,r['afs']+len(tbl)-old)
    struct.pack_into('<I',o,0x38,r['tot']+delta)
    struct.pack_into('<I',o,0x92d,r['osz']+len(P)); struct.pack_into('<I',o,0x935,len(P))
    return bytes(o)
def deflate(b):
    c=zlib.compressobj(9,zlib.DEFLATED,-15); return c.compress(b)+c.flush()
def inflate(b): return zlib.decompress(b,-15)
