"""정품 게임에서 빌드에 필요한 원본을 꺼낸다 -> original/, work/all.json. 사용: python -X utf8 tools/extract.py "<게임 폴더>" """
import sys,os,json,hashlib,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import smbloc as L
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Steam 빌드 17068112 원본의 SHA-256
WANT={'Root.mt':'98a9be416d29aea6a56bda1965c0797c3461a9af84c6e155a18a970b6b3fc684','localization/localization.ja-JP.mt':'5fc5cfe91102d2963a22c5065f31cc41c0f5155a3b605490790151f2f5adb341','localization/localization.en-US.mt':'12ddf8496a4d5bcfcd228bfd9f449d1dab3e82e5b7dd4000784f4395081075fe','StaticAssetsStadiumShared.mt.index':'58ff98df6ccdbce5dee39c556be10121da1b0bef30a5c935ea14e19a89afb55c'}
def main(game):
    os.makedirs(R+'/original',exist_ok=True); os.makedirs(R+'/work',exist_ok=True)
    for f,h in WANT.items():
        p=f'{game}/D3D12/assets/{f}'
        if hashlib.sha256(open(p,'rb').read()).hexdigest()!=h: raise SystemExit(f'원본이 아닙니다: {p}\n패치를 복원하거나 Steam 무결성 검사를 한 뒤 다시 실행하세요.')
        shutil.copyfile(p,R+'/original/'+os.path.basename(f))
    e,j=(L.parse(L.inflate(open(R+f'/original/localization.{x}.mt','rb').read())) for x in('en-US','ja-JP')); assert e['keys']==j['keys']
    json.dump([list(x) for x in zip(e['keys'],e['vals'],j['vals'])],open(R+'/work/all.json','w',encoding='utf8'),ensure_ascii=False); print('strings',e['n'])
if __name__=='__main__': main(sys.argv[1])
