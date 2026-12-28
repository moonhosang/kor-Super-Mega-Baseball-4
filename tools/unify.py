"""묶음 간 용어 통일 -> work/fix.json"""
import sys,json,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import qa
I=qa.items; ko={}; [ko.update(qa.load(n)) for n in range(1,8)]
G=[('투구판','투수판'),('표준','기본'),('준결승','4강'),('자동 주자','승부치기'),('고의사구','고의4구'),('희망 연봉','요구 연봉'),('FA 풀','FA 명단'),('능력치 변화 이벤트','능력치 변동 이벤트'),('재계약 의사','재계약 의향'),('접속이 끊','연결이 끊'),('접속을 끊','연결을 끊'),('플레이 볼','플레이볼'),('치고 달리기','히트앤드런'),
('BroBoom','브로붐'),('Broboom','브로붐'),('브로 붐','브로붐'),('Squelch','스퀠치'),('Gravy Gulp는','그레이비 꿀꺽은'),('Gravy Gulp','그레이비 꿀꺽'),('Just For Bros','저스트 포 브로스'),('Sluggerade','슬러거레이드'),('Ham Fist','햄 피스트')]
F={}
for i,v in ko.items():
    x=v
    for a,b in G: x=x.replace(a,b)
    if x!=v: F[i]=x
def s(i,v): F[i]=v
def r(i,a,b): v=F.get(i,ko[i]); assert a in v,(i,a,v); F[i]=v.replace(a,b)
s(1647,'{0}, {4} {1}호 홈런 ({2}m), {3}타점.'); s(1701,'대기록: {0}, {2} {1}호 홈런 ({3}m)!'); s(2275,'{0}m'); r(2031,'100마일이','시속 160km가')
s(4332,'직전 투구: {0} km/h'); s(4333,'{0} km/h'); s(4336,'km/h'); s(4337,'km/h!'); s(4338,'km/h!!'); s(6008,'{0}m 이상 홈런'); s(6009,'{0}m 미만 홈런')
for i in(4102,4104,4106,4108,4110,4112): r(i,'{0}','{0}위')
s(5498,'{1}회 {0}: {2} {3}-{4} 리드'); s(5499,'{1}회 {0}: {2}-{3} 동점'); s(5972,'{0}지난 페넌트 레이스에서 {2}팀 중 {1}위를 기록했습니다{3}')
s(645,'연장 1회'); s(646,'연장 2회'); s(647,'연장 3회'); s(235,'특성\n효력'); s(922,'리그 개인 순위'); s(818,'새 야수'); r(904,'노쇠화와','노화 및'); s(5631,'패'); s(5635,'승'); s(2371,'커트맨에게 송구'); s(4125,ko[6030]); s(5608 if False else 2005,'게임 방법'); s(4048,'게임 방법'); s(1920,'작전'); s(2002,'프로 팁'); s(670,'채팅 설정'); s(5627,'선택한 이닝부터 매 초/말 공격을\n주자 2루 상황에서 시작합니다. (정규 시즌 한정)'); s(744,ko[1614])
bad=[(i,qa.check(i,v)) for i,v in F.items() if qa.check(i,v)]; print('fixes',len(F),'qa errors',bad)
json.dump({str(k):v for k,v in F.items()},open(qa.root+'fix.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
