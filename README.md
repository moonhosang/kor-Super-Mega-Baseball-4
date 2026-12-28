# (kor) Super Mega Baseball 4

Super Mega Baseball 4 (Steam) 비공식 한국어 패치입니다.

**[패치 내려받기 (v1.0)](https://github.com/moonhosang/kor-Super-Mega-Baseball-4/raw/main/SMB4_Korean_Patch_v1.0.zip)**

## 게임 화면
![메인 메뉴](images/game-1-main-menu.jpg)

![도움말: 팀 케미](images/game-2-team-chemistry.jpg)

![시즌 허브](images/game-3-season-hub.jpg)

## 설치
> **설치한 뒤 Steam 언어를 꼭 "日本語(일본어)"로 바꾸세요.** 한국어를 게임의 일본어 자리에 넣기 때문에, 영어로 두면 그대로 영어로 나옵니다.

### 1. 게임을 종료합니다

### 2. 게임 폴더를 엽니다
라이브러리에서 게임을 우클릭하고 "속성..."을 누릅니다.

![게임 우클릭 메뉴의 속성](images/1-steam-properties.png)

"설치된 파일"에서 "로컬 파일 탐색"을 누르면 게임 폴더가 열립니다.

![설치된 파일 화면의 로컬 파일 탐색](images/2-browse-local-files.png)

### 3. 게임 폴더에 압축을 풉니다
D3D12 폴더와 supermegabaseball 파일이 보이는 곳에 풀면 됩니다. `KoreanPatch_Backup`은 패치를 설치한 뒤에 생기는 폴더라 처음에는 없습니다.

![게임 폴더의 파일 목록](images/3-game-folder.png)

### 4. `SMB4_Korean_Patch.exe`를 실행해 설치합니다
압축을 푼 폴더에서 SMB4_Korean_Patch를 두 번 클릭합니다.

![압축을 푼 폴더에서 SMB4_Korean_Patch를 두 번 클릭합니다.](images/4a-run-installer.png)

"Windows의 PC 보호" 창이 뜨면 "추가 정보"를 누릅니다. 서명이 없는 프로그램이라 나오는 경고이며, 뜨지 않으면 넘어가세요.

![Windows의 PC 보호 창이 뜨면 추가 정보를 누릅니다.](images/4b-smartscreen-more-info.png)

앱 이름이 SMB4_Korean_Patch.exe인지 확인하고 "실행"을 누릅니다.

![앱 이름이 SMB4_Korean_Patch.exe인지 확인하고 실행을 누릅니다.](images/4c-smartscreen-run.png)

게임 폴더는 자동으로 찾습니다. "게임을 찾았습니다"가 보이면 "한국어 패치 설치"를 누르세요. 원본을 백업한 뒤 설치합니다.

![한국어 패치 설치 프로그램](images/4-installer.png)

### 5. Steam 언어를 일본어로 바꿉니다
다시 게임을 우클릭해 "속성..."을 열고, "일반"의 "언어"에서 "日本語(일본어)"를 선택합니다.

![일반 화면의 언어 선택](images/5-steam-language.png)

### 6. 게임을 실행합니다
음성이 일본어로 나오면 게임 옵션의 오디오 설정에서 "음성 언어"를 "영어"로 바꾸세요.

문제 해결과 키보드/마우스 조작법은 [사용법.html](사용법.html)에 있습니다. 압축 파일에도 들어 있으며, 내려받아 브라우저로 여세요.

## 제거
설치기에서 "원본으로 복원"을 누르고 Steam 언어를 되돌립니다.

게임 폴더의 `KoreanPatch_Backup`은 복원하거나 패치를 새로 설치할 때 필요하니 지우지 마세요. 이미 지웠다면 Steam에서 게임 우클릭 > 속성 > 설치된 파일 > "게임 파일 무결성 검사"를 한 뒤 다시 설치하세요.

## 알아두기
- Steam 빌드 17068112 기준입니다. 버전이 다르면 파일을 바꾸지 않고 멈춥니다.
- 설치와 복원은 파일 단위로 검증했지만, 게임 속 모든 화면을 확인하지는 못했습니다. 잘리거나 어색한 글자는 Issues에 스크린샷으로 알려 주세요.
- 약관, PlayStation/Switch 패드 안내, 선수 이름은 영어로 나옵니다. 도움말 속 게임 화면 사진도 대부분 영어로 나옵니다.
- 서명이 없는 프로그램이라 Windows SmartScreen 경고가 뜰 수 있습니다.
- 게임 실행 파일은 수정하지 않습니다. 온라인 모드에서의 사용은 본인 판단에 따릅니다.

## 저장소 구성
- `사용법.html`: 사진이 있는 사용법 (인터넷 없이 열림)
- `images/`: 안내 사진
- `GLOSSARY.md`: 용어집과 번역 지침
- `work/`: 번역문
- `tools/`: 빌드 도구와 설치기 소스 (빌드에 필요한 게임 원본 파일은 포함하지 않음)

## 글꼴과 권리
글꼴은 [Pretendard](https://github.com/orioncactus/pretendard) (© 2021 Kil Hyung-jin, SIL Open Font License 1.1)를 사용했습니다. 게임 원본 파일은 들어 있지 않으며 정품 게임이 필요합니다. Super Mega Baseball, Metalhead, EA는 각 소유자의 상표이며 이 패치와 관련이 없습니다.
