# SMB4 한국어판 스타일 가이드 · 용어집 (모든 번역의 기준)

## 문체
- KBO 중계·야구 기사와 국내 야구 게임(프로야구스피리츠/컴프야/MLB 더 쇼 한국 팬덤)에서 쓰는 자연스러운 야구 용어. 직역·번역투·일본식 표현 금지.
- 설명/도움말/안내/오류: 합니다체("~합니다", "~하세요"). 메뉴/버튼/제목/항목: 명사형("시즌 시작", "선수 편집"). 짧은 확인 질문: "~하시겠습니까?"
- 특성(Trait) 설명, 훈련 효과 등 짧은 효과문: 명사형 종결 ("컨택 {0}", "도루 시도 시 주루 속도 증가").
- 뉴스(FranchiseNews): 스포츠 기사체 "~했다" 로 통일. 감독의 순간(ManagerMoment)·채팅(ChatMessages)·훈련 설명·로딩 팁의 유머는 살려서 재치 있게. ManagerMoment 서술은 합니다체, 채팅은 짧은 반말/구어.
- 대문자 영어는 그냥 한국어로. 느낌표·말줄임표는 원문에 맞춤(말줄임표는 "...").
- UI 문자열은 영어 원문보다 길어지지 않게 짧게.
- 인칭: "당신" 쓰지 않기. 생략하거나 "유저"/"내 팀".
- 문장부호는 ASCII 위주(, . ! ? : ( ) - " ' ...). ㄱ~ㅎ 단독 자모, 전각문자, 가운뎃점(·), 「」, 〜, 화살표 등 특수기호 사용 금지.

## 기술 규칙 (위반 시 게임 오류)
- {0} {1:...} 같은 변수, [color=...] [image=...] [font-scale=...] 태그, <none> 등은 글자 그대로 전부 유지(개수 동일). 순서는 한국어 어순에 맞게 바꿔도 됨.
- \n(줄바꿈)은 레이아웃용. 문단/목록 구분 줄바꿈은 유지하고, 문장 중간의 줄바꿈은 비슷한 위치에 두거나 필요 없으면 제거.
- 앞뒤 공백, 문자열 시작/끝의 공백 유지. 빈 문자열은 빈 문자열.
- 변수 뒤 조사: 받침을 알 수 없으므로 조사를 피해 다시 쓴다. 예) "{0} signed {1}" → "{0}, {1} 영입" / "{0} 선수가", "{0} 팀은", "{0} 구단이". 정말 불가피할 때만 "{0}이(가)", "{0}을(를)", "{0}은(는)".
- 서수/복수 처리용 조각("th","st","s" 등)은 문맥 키를 보고: 서수 접미사는 빈칸 대신 "번째"/"위"/"회" 중 맞는 것.

## 스탯 약어는 영문 유지
AVG OBP SLG OPS ERA WHIP HR RBI SB CS H R BB SO K AB PA IP G GS CG SHO SV W L WPCT E PB HBP TB OVR POW CON SPD FLD ARM VEL JNK ACC / 포지션 약어 P C 1B 2B 3B SS LF CF RF IF OF DH PH PR SP RP CP / 구종 약어 4F 2F CF CB SL CH SB FK

## 스탯 (전체 이름)
Batting Average 타율 | On-base Percentage 출루율 | Slugging Percentage 장타율 | ERA 평균자책점 | At-Bats 타수 | Plate Appearances 타석 | Hits 안타 | Single 1루타 | Double 2루타 | Triple 3루타 | Home Run 홈런 | Extra-base Hits 장타 | Total Bases 루타 | Runs 득점 | RBI 타점 | Walk/Base on Balls 볼넷 | Hit By Pitch 몸에 맞는 볼 | Hit Batsmen 사구 허용 | Strikeout 삼진(투수 통계는 탈삼진) | Stolen Base 도루 | Caught Stealing 도루 실패 | Sacrifice Fly 희생플라이 | Sacrifice Hit/Bunt 희생번트 | Error 실책 | Passed Ball 포일 | Wild Pitch 폭투 | Innings Pitched 이닝 | Earned Runs 자책점 | Runs Allowed 실점 | Hits Allowed 피안타 | Home Runs Allowed 피홈런 | Opponent AVG 피안타율 | Opponent OBP 피출루율 | Win 승(리) | Loss 패(배) | Save 세이브 | Complete Game 완투 | Shutout 완봉 | Games Started 선발 등판 | Number of Pitches 투구 수 | Total Batters Faced 상대 타자 수 | Winning Percentage 승률 | Games Back 승차 | Run Differential 득실차

## 포지션
Pitcher 투수 | Starting Pitcher/Starter 선발 투수 | Relief Pitcher/Reliever 구원 투수(불펜 투수) | Closing Pitcher/Closer 마무리 투수 | Catcher 포수 | First/Second/Third Baseman 1/2/3루수 | Shortstop 유격수 | Left/Center/Right Fielder 좌익수/중견수/우익수 | Infielder 내야수 | Outfielder 외야수 | Designated Hitter 지명타자 | Pinch Hitter 대타 | Pinch Runner 대주자 | Batter/Hitter 타자 | Baserunner/Runner 주자 | Bench 벤치 | Bullpen 불펜 | Rotation 선발 로테이션 | Lineup 라인업 | Batting Order 타순 | Roster 로스터 | Position Player 야수

## 구종
4-Seam Fastball 포심 패스트볼 | 2-Seam Fastball 투심 패스트볼 | Cut Fastball 커터 | Curveball 커브 | Slider 슬라이더 | Change-up 체인지업 | Forkball 포크볼 | Screwball 스크루볼 | Fastball 패스트볼 | Off-speed 변화구 | Breaking ball 브레이킹볼

## 경기 용어
Inning 이닝(N회) | Top/Bottom 초/말 | Strike Zone 스트라이크존 | Ball 볼 | Strike 스트라이크 | Out 아웃 | Foul 파울 | Fair 페어 | Count 볼카운트 | Bases loaded 만루 | Grand Slam 만루홈런 | Double Play 병살(타) | Force Out 포스아웃 | Tag 태그 | Pickoff 견제 | Steal 도루 | Slide 슬라이딩 | Dive 다이빙 | Bunt 번트 | Check Swing 체크 스윙 | Contact Swing 컨택 스윙 | Power Swing 파워 스윙 | Power Pitch 파워 투구 | Power Throw 파워 송구 | Reticle 조준점 | Pitch(n.) 투구 | Pitch selection 구종 선택 | Windup 와인드업 | Swing 스윙 | Whiff 헛스윙 | Fly ball 뜬공 | Ground ball 땅볼 | Line drive 라인드라이브 | Pop fly 내야 뜬공 | Walk-off 끝내기 | Mercy Rule 콜드게임(자비 규칙) | Extra Innings 연장전 | Mound Visit 마운드 방문 | Warm up 몸풀기 | Substitution 선수 교체 | Injury 부상 | Offense 공격 | Defense 수비 | Throw 송구 | Home Team 홈팀 | Away Team 원정팀 | Lead off 리드(주자)/선두타자(타자) | Advance 진루 | Retreat 귀루 | Infield In 내야 전진 | Stadium/Ballpark 구장 | Umpire 심판

## 능력치
Skill 능력치 | Power 파워 | Contact 컨택 | Speed 스피드 | Fielding 수비 | Arm 송구 | Velocity 구속 | Junk 변화구 | Accuracy 제구 | Overall 종합 | Stamina 스태미나 | Rating/Grade 등급 | Trait 특성 | Secondary Position 보조 포지션 | Bats/Throws 타석/투구 | Right/Left/Switch 우/좌/양 (우투, 좌타, 양타)

## SMB 고유 시스템
Mojo 모조 | Fitness 컨디션 | Ego 에고 | Pressure 압박감 | Chemistry 케미 | Team Chemistry 팀 케미 | Loyalty 충성도 | Starpoints 스타포인트 | Super Mega 슈퍼 메가(시리즈명 Super Mega Baseball 4, SMB4는 영문 유지) | Clutch 클러치
모조 단계: Rattled 멘붕 | Tense 긴장 | Neutral 보통 | Locked In 집중 | On Fire 불타오름 | Jacked 무아지경
컨디션 단계: Hurt 부상 | Weak 저조 | Strained 피로 | Well 양호 | Fit 좋음 | Juiced 절정
케미 유형: Competitive 승부욕(CMP→승부) | Crafty 지능(CRA→지능) | Disciplined 규율(DIS→규율) | Scholarly 탐구(SCH→탐구) | Spirited 활력(SPI→활력)
에고 난이도: Casual 캐주얼 | Easy 쉬움 | Medium 보통 | Tough 까다로움 | Hard 어려움 | Serious 진지함 | Elite 엘리트 | Master 마스터 | Extreme 익스트림 | Super Mega 슈퍼 메가

## 모드/화면
Exhibition 친선 경기 | Season 시즌 | Franchise 프랜차이즈 | Elimination 토너먼트 | Pennant Race 페넌트 레이스 | Custom Pennant Race 커스텀 페넌트 레이스 | Online Leagues 온라인 리그 | Shuffle Draft 셔플 드래프트 | Fantasy Draft 판타지 드래프트 | Practice 연습 | Customization 커스터마이즈 | Options 옵션 | Leaderboards 순위표 | Standings 순위 | Schedule 일정 | Playoffs 포스트시즌 | Championship 챔피언십 | Conference 콘퍼런스 | Division 디비전(지구) → "지구" | Wild Card 와일드카드 | Regular Season 정규 시즌 | Offseason 오프시즌 | Spectate 관전 | Simulate 시뮬레이션 | Matchmaking 매치메이킹 | Party 파티 | Party Leader 파티장 | Cross-Platform 크로스 플랫폼 | League 리그 | Team 팀 | Player 선수(사용자를 뜻하면 플레이어) | User 유저 | Hub 허브 | Uniform 유니폼 | Logo 로고 | Team Audio 팀 오디오 | Walk-up Music 등장곡

## 프랜차이즈
Sign 영입/계약 | Release 방출 | Free Agent FA(자유계약선수) → "FA" | Trade 트레이드 | Salary 연봉 | Payroll 총연봉 | Budget 예산 | Surplus 잉여금 | Contract 계약 | Extension 재계약 | Retire 은퇴 | Rookie 신인 | Player Development 선수 육성 | Training 훈련 | Manager Moment 감독의 순간 | Draft 드래프트 | Farm/Prospect 유망주 | Coach 코치 | Manager 감독 | Retention 선수 유지 → "잔류"

## 팀 이름 (한글 음차)
Beewolves 비울브스 | Blowfish 블로피시 | Boomers 부머스 | Buzzards 버저즈 | Crocodons 크로커돈스 | Empire 엠파이어 | Freebooters 프리부터스 | Grapplers 그래플러스 | Heaters 히터스 | Herbisaurs 허비소어스 | Hot Corners 핫코너스 | Jacks 잭스 | Joyriders 조이라이더스 | Mammotanks 매머탱크스 | Moonstars 문스타스 | Moose 무스 | Nemesis 네메시스 | Originators 오리지네이터스 | Overdogs 오버독스 | Platypi 플래티파이 | Rakers 레이커스 | Sand Cats 샌드캣츠 | Sawteeth 소티스 | Sirloins 설로인스 | Spirit 스피릿 | Thrillers 스릴러스 | Wideloads 와이드로즈 | Wild Pigs 와일드피그스
## 구장 (한글 음차)
Testosto Park 테스토스토 파크 | Apple Field 애플 필드 | Sakura Hills 사쿠라 힐스 | Colonial Plaza 콜로니얼 플라자 | Swagger Center 스웨거 센터 | Motor Yard 모터 야드 | Bingata Bowl 빙가타 볼 | Emerald Diamond 에메랄드 다이아몬드 | Shaka Sports Turf 샤카 스포츠 터프 | Red Rock Park 레드 록 파크 | El Viejo Stadium 엘 비에호 스타디움 | Founder's Field 파운더스 필드 | Big Sky Park 빅 스카이 파크 | Lafayette Corner 라파예트 코너 | Tiger Den 타이거 덴 | Parque Jardineros 파르케 하르디네로스 | Stade Royale 스타드 루아얄 | Battery Bay 배터리 베이 | The Corral 더 코랄 | Golden Field 골든 필드 | Whacker's Wheel 왜커스 휠 | Peril Point 페릴 포인트 | Ciudad de Colores 시우다드 데 콜로레스 | Castillo Arena 카스티요 아레나
선수·곡명·성우·회사명·사람 이름(Credits, 곡 제목 TrackName)은 영문 유지.

## 특성 이름
Easy Target 만만한 타자 | Mind Gamer 심리전의 달인 | Ace Exterminator 에이스 킬러 | Bad Ball Hitter 배드볼 히터 | Base Jogger 느린 베이스 러닝 | Base Rounder 베이스 러닝 장인 | Slow Poke 굼벵이 | Sprinter 스프린터 | Bunter 번트 장인 | Crossed Up 사인 미스 | Distractor 신경 쓰이는 주자 | Dive Wizard 다이빙의 마법사 | Injury Prone 유리몸 | Durable 강철몸 | Elite X 엘리트 X | First Pitch Prayer 초구 울렁증 | First Pitch Slayer 초구 킬러 | Falls Behind 불리한 카운트 | Gets Ahead 유리한 카운트 | Little Hack 툭 갖다 대기 | Big Hack 풀스윙 | Butter Fingers 기름손 | Magic Hands 마법의 손 | Reverse Splits 역스플릿 | Specialist 스페셜리스트 | Meltdown 멘탈 붕괴 | Metal Head 강철 머리 | Consistent 꾸준함 | Volatile 기분파 | Fastball Hitter 패스트볼 킬러 | Off-speed Hitter 변화구 킬러 | CON vs LHP 좌투 상대 컨택 | CON vs RHP 우투 상대 컨택 | POW vs LHP 좌투 상대 파워 | POW vs RHP 우투 상대 파워 | Choker 새가슴 | Clutch 클러치 | Rally Starter 추격의 불씨 | RBI Zero 찬스 울렁증 | RBI Hero 타점 본능 | Sign Stealer 사인 훔치기 | Bad Jumps 느린 스타트 | Stealer 대도 | Easy Jumps 도루 허용 | Pick Officer 도루 저지 | Stimulated 각성 | BB Prone 볼넷 남발 | Composed 침착함 | Noodle Arm 소녀 어깨→"물어깨" | Cannon Arm 강견 | Surrounded 위기 울렁증 | Rally Stopper 위기 관리 | Whiffer 헛스윙 머신 | Tough Out 끈질긴 타자 | K Neglecter 결정구 부족 | K Collector 삼진 수집가 | Two Way (X) 투타겸업 (X) | Utility 유틸리티 | Pinch Perfect 대타의 신 | Wild Thing 와일드 씽 | Wild Thrower 송구 불안 | Workhorse 이닝 이터 | High Pitch 높은 공 | Inside Pitch 몸쪽 공 | Low Pitch 낮은 공 | Outside Pitch 바깥쪽 공 | No Trait 특성 없음
