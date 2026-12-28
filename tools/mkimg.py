"""Redraw labels of the English quick-reference/news atlases in Korean; emit changed BC7 blocks only."""
import zlib,struct,io,os,sys,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B=os.environ.get('SMB4_DIR','C:/Program Files (x86)/Steam/steamapps/common/Super Mega Baseball 4')+'/D3D12/assets/gui/baseball/ImageAtlases/'
def dds(raw,w,h):
    hd=struct.pack('<4s7I44x',b'DDS ',124,0x1007,h,w,len(raw),0,1)+struct.pack('<2I4s5I',32,4,b'DX10',0,0,0,0,0)+struct.pack('<5I',0x1000,0,0,0,0)+struct.pack('<5I',98,3,0,1,0)
    return Image.open(io.BytesIO(hd+raw)).convert('RGBA')
WT=np.array([0,4,9,13,17,21,26,30,34,38,43,47,51,55,60,64])
def bc7(bl):
    """bl: (N,16,4) uint8 -> (N,16) bytes, mode 6"""
    p=bl.astype(np.float64); N=len(p); mu=p.mean(1,keepdims=True); q=p-mu
    cov=np.einsum('nij,nik->njk',q,q); v=np.linalg.eigh(cov)[1][:,:,-1]; t=np.einsum('nij,nj->ni',q,v)
    e=[np.clip(mu[:,0]+v*t.min(1)[:,None],0,255),np.clip(mu[:,0]+v*t.max(1)[:,None],0,255)]
    Q=[];E8=[];PB=[]
    for x in e:
        best=None
        for pb in(0,1):
            c=np.clip(np.round((x-pb)/2),0,127).astype(int); r=c*2+pb; err=((r-x)**2).sum(1)
            if best is None: best=[err,c,r,np.zeros(N,int)]
            else:
                m=err<best[0]; best[1][m]=c[m]; best[2][m]=r[m]; best[3][m]=1
        Q.append(best[1]);E8.append(best[2]);PB.append(best[3])
    pal=((64-WT)[None,:,None]*E8[0][:,None]+WT[None,:,None]*E8[1][:,None]+32)>>6
    idx=((p[:,:,None]-pal[:,None])**2).sum(3).argmin(2)
    sw=idx[:,0]>=8
    idx[sw]=15-idx[sw]
    for a in(Q,PB): 
        x,y=a[0].copy(),a[1].copy(); a[0][sw]=y[sw]; a[1][sw]=x[sw]
    bits=np.zeros((N,128),np.uint8); o=0
    def w(val,n):
        nonlocal o
        for k in range(n): bits[:,o+k]=(val>>k)&1
        o+=n
    w(np.full(N,64),7)
    for ch in range(4): w(Q[0][:,ch],7); w(Q[1][:,ch],7)
    w(PB[0],1); w(PB[1],1); w(idx[:,0],3)
    for i in range(1,16): w(idx[:,i],4)
    assert o==128
    return np.packbits(bits,axis=1,bitorder='little')
def blocks(a): 
    h,w=a.shape[:2]; return a.reshape(h//4,4,w//4,4,4).swapaxes(1,2).reshape(-1,16,4)
K=[ # half-scale coords: x0,y0,x1,y1,align,text
(212,75,360,100,'r','견제'),(708,70,792,95,'l','투수판 이탈'),(716,163,846,188,'l','일반 투구'),(767,203,908,258,'l','파워 투구\n(누르기/떼기)'),(174,197,233,222,'r','일시정지'),(153,248,317,273,'r','구종 선택'),(77,288,234,342,'r','선택 숨기기\n(화면 공유)'),(128,355,233,380,'r','선수 교체'),(767,303,922,330,'l','구종 순환'),(767,369,860,394,'l','투구 조준'),(528,426,682,451,'l','구종 순환'),(131,441,235,466,'l','작전'),(336,441,429,466,'l','텍스트 채팅'),(740,534,903,559,'l','기본 설정'),
(266,672,406,697,'r','베이스로 송구'),(632,728,772,753,'l','베이스로 송구'),(755,767,900,793,'l','중계/커트'),(783,811,906,863,'l','점프 (위)\n다이빙 (아래)'),(151,798,211,823,'r','일시정지'),(165,853,350,879,'r','선수 선택/이동'),(168,906,211,931,'r','다이빙'),(66,956,211,981,'r','야수 변경'),(749,967,863,993,'l','베이스 선택'),(542,1001,595,1027,'l','점프'),(117,1042,211,1067,'r','텍스트 채팅'),(740,1135,903,1160,'l','기본 설정'),
(279,1279,396,1335,'r','전원 도루/\n전원 진루'),(508,1279,685,1335,'l','전원 도루 취소/\n전원 귀루'),(702,1323,858,1379,'l','주자 보내기\n(클릭 후 드래그)'),(167,1400,227,1425,'r','일시정지'),(131,1452,359,1478,'r','도루/주자 보내기'),(98,1491,227,1546,'r','선행 주자\n진루'),(92,1556,227,1612,'r','선택 주자\n멈춤'),(778,1420,866,1504,'l','선택 주자\n변경'),(778,1541,904,1597,'l','주자/베이스\n선택'),(525,1613,681,1669,'l','후속 주자\n귀루'),(133,1643,227,1668,'r','텍스트 채팅'),
(1560,1327,1702,1353,'c','컨택 스윙'),(1737,1384,1880,1439,'l','파워 스윙\n(누르기/떼기)'),(1128,1400,1188,1425,'r','일시정지'),(1737,1465,1789,1491,'l','번트'),(1102,1505,1188,1530,'r','타석 이탈'),(1082,1557,1188,1582,'r','선수 교체'),(1737,1557,1836,1583,'l','스윙 조준'),(1094,1643,1188,1668,'r','텍스트 채팅'),(1717,1736,1880,1761,'l','기본 설정')]
X=[(215,116,298,142,'c','투수판 이탈'),(663,116,766,142,'c','작전'),(402,169,496,194,'c','텍스트 채팅'),(716,272,820,297,'l','선수 교체'),(718,309,847,334,'l','일반 투구'),(718,347,859,402,'l','파워 투구\n(누르기/떼기)'),(215,379,305,404,'r','투구 조준'),(181,462,331,487,'c','견제'),(586,462,750,487,'l','구종 선택'),(439,491,551,547,'l','수비 위치\n조정'),
(262,678,336,732,'r','야수\n변경'),(630,706,674,731,'c','다이빙'),(400,746,494,771,'c','텍스트 채팅'),(183,764,262,819,'r','중계/\n커트'),(686,778,739,804,'l','점프'),(670,902,811,986,'l','베이스로 송구\n(탭) 또는\n(누르기/떼기)'),(185,975,317,1030,'r','선수 선택\n선수 이동'),(588,1055,750,1110,'l','점프 (위로 밀기)\n다이빙 (아래로 밀기)'),
(220,1287,349,1342,'r','선행 주자\n진루'),(630,1287,783,1342,'l','후속 주자\n귀루'),(401,1362,495,1387,'c','텍스트 채팅'),(176,1377,293,1432,'r','전원 도루/\n전원 진루'),(680,1377,858,1432,'l','전원 도루 취소/\n전원 귀루'),(675,1527,798,1553,'l','주자 보내기'),(180,1577,320,1603,'r','주자 선택'),(206,1644,309,1669,'r','도루'),(121,1731,277,1757,'c','베이스로 진루'),(324,1731,470,1757,'c','베이스로 귀루'),(637,1664,845,1690,'l','선택 주자 보내기'),(637,1714,843,1739,'l','선택 주자 멈추기'),(219,1695,237,1720,'c','/'),(421,1695,439,1720,'c','/'),
(1605,1320,1752,1346,'c','타석 이탈 (누르기)'),(1377,1353,1470,1378,'c','텍스트 채팅'),(1685,1461,1790,1486,'l','선수 교체'),(1685,1496,1735,1521,'l','번트'),(1685,1531,1826,1556,'l','컨택 스윙'),(1685,1568,1826,1623,'l','파워 스윙\n(누르기/떼기)'),(1197,1586,1296,1612,'r','스윙 조준'),(1586,1674,1786,1729,'l','파워 스윙\n(아래/위로 밀기)')]
N=[(178,152,602,186,'l','온라인 리그 및 게임플레이 신규 기능',(0,255,240)),(109,240,428,275,'l','온라인 리그에 CPU 팀 추가 가능'),(109,283,571,317,'l','선발 투수를 지명타자로 기용 가능'),(109,328,672,360,'l','그 외 경기 안팎의 다양한 개선 사항!',(150,150,150)),(178,812,396,846,'l','얼터네이트 유니폼',(0,255,240)),(109,902,513,937,'l','팀당 얼터네이트 유니폼 최대 6벌 제작'),(109,945,524,1021,'l','팀 컬러나 추가 색상으로\n나만의 유니폼 디자인'),(109,1029,583,1063,'l','경기 전 라인업 화면에서 유니폼 선택')]
OFF={'nw':1456}
JOBS={'nw':('NewsScreen/GUI_NewsItem%s',N),'kbm':('QuickReference%s/Steam/QuickReferenceKBM',K),'xb':('QuickReference%s/XBone/QuickReference',X)}
def job(name,out):
    p,L=JOBS[name]; d=zlib.decompress(open(B+p%''+'.agx.mt.stream','rb').read(),-15); n=struct.unpack_from('<I',d,80)[0]; pix=np.frombuffer(d[-n:],np.uint8)
    src=ImageOps.flip(dds(pix[:4096*4096].tobytes(),4096,4096)); im=src.convert('RGB'); D=ImageDraw.Draw(im)
    O=OFF.get(name,490)
    for x0,y0,x1,y1,al,t,*col in L:
        bx=(2*x0-4,O+2*y0-2,2*x1+4,O+2*y1+4)
        c=np.asarray(im.crop(bx)).reshape(-1,3); u,k=np.unique(c,axis=0,return_counts=True); bg=tuple(int(v) for v in u[k.argmax()]); D.rectangle(bx,fill=bg)
        ls=t.split('\n'); n2=len(ls); y=2*y0+O; H=2*(y1-y0)
        for i,s in enumerate(ls):
            f=ImageFont.truetype(ROOT+'/fonts/pretendard/Pretendard-SemiBold.otf',52 if name=='nw' else 44); cy=y+H*(2*i+1)/(2*n2)
            ax={'l':2*x0+6,'r':2*x1-6,'c':x0+x1}[al]; D.text((ax,cy),s,font=f,fill=col[0] if col else (255,255,255),anchor={'l':'lm','r':'rm','c':'mm'}[al])
    im.crop((0,O,3908,4096)).resize((1954,(4096-O)//2)).save(out+f'/{name}_ko.png')
    ko=ImageOps.flip(im).convert('RGBA'); en=ImageOps.flip(src.convert('RGB')).convert('RGBA'); off=0; w=4096; res=[]
    while off<n:
        a=np.asarray(ko if w==4096 else ko.resize((w,w),Image.BOX)); b=np.asarray(en if w==4096 else en.resize((w,w),Image.BOX))
        if w<4: break
        A,Bk=blocks(a),blocks(b); ch=np.nonzero((A!=Bk).any((1,2)))[0]
        if len(ch): res.append((ch+off//16,bc7(A[ch])))
        off+=w*w; w//=2
    idx=np.concatenate([r[0] for r in res]).astype('<u4'); dat=np.concatenate([r[1] for r in res])
    q=pix.copy().reshape(-1,16); q[idx]=dat; chk=ImageOps.flip(dds(q.tobytes()[:4096*4096],4096,4096)).convert('RGB')
    e=np.abs(np.asarray(chk).astype(int)-np.asarray(im).astype(int)); print(name,'blocks',len(idx),'max err',e.max(),'mean',round(e.mean(),4))
    np.savez_compressed(ROOT+f'/work/img_{name}.npz',idx=idx,dat=dat)
if __name__=='__main__': job(sys.argv[1],sys.argv[2])
