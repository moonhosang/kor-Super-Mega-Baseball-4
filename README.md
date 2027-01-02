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

## 백신이 자꾸 막을 때
일부 백신이 서명 없는 설치기를 오진해 막거나 지울 수 있습니다. 먼저 백신의 **보호 기록에서 이 파일을 "허용" 또는 "복원"**한 뒤 다시 실행해 보세요. 그래도 자꾸 막으면, 내려받은 **`SMB4_Korean_Patch.exe` 파일 하나만** 예외로 둘 수 있습니다(**마지막 방법**). 백신 전체를 끄지는 마세요.

1. 검색에 **"Windows 보안"**을 쳐서 엽니다.
2. **"바이러스 및 위협 방지"**를 누르고, "바이러스 및 위협 방지 설정" 아래의 **"설정 관리"**를 누릅니다.
3. 맨 아래 **"제외"**에서 **"제외 추가 또는 제거"**를 누릅니다. "예"가 뜨면 누릅니다.
4. **"제외 추가 > 파일"**을 누르고, 내려받은 **`SMB4_Korean_Patch.exe`**를 고릅니다.

설치기는 한 번만 실행하므로, 설치가 끝나면 이 예외는 지워도 됩니다. 설치기가 하는 일은 공개된 소스 [`tools/Installer.cs`](tools/Installer.cs)에 모두 적혀 있습니다.

> 예외로 둔 파일은 백신이 검사하지 않습니다. 백신 전체를 끄지는 마세요.

## exe가 걱정된다면
서명이 없는 exe라 의심하는 것이 당연합니다. 소스를 모두 공개했고, 배포한 exe가 그 소스에서 나왔는지 직접 확인할 수 있습니다.

### 이 프로그램이 하는 일
소스는 [`tools/Installer.cs`](tools/Installer.cs) 파일 하나입니다.

| 코드 | 하는 일 |
|---|---|
| `Near()`, `Find()` | 압축을 푼 위치와 Steam 라이브러리에서 게임 폴더를 찾음 (레지스트리는 Steam 설치 경로를 **읽기만** 함) |
| `Install()` | 게임 파일이 지원하는 버전인지 확인하고 한국어 텍스트, 글꼴, 도움말 그림을 넣음 |
| `Make()` | 텍스트와 글꼴 정보, 파일 목록의 완성된 결과를 SHA-256으로 검사해 다르면 게임 파일을 바꾸기 전에 멈춤 |
| `Put()` | 원본을 `KoreanPatch_Backup`에 백업한 뒤 파일을 바꿈 |
| `Restore()` | 백업으로 되돌리고 패치가 추가한 파일과 백업 폴더를 지움 |

- 인터넷에 접속하는 코드가 없습니다.
- 레지스트리에 쓰지 않고, 시작 프로그램이나 서비스를 등록하지 않습니다.
- 게임 폴더의 `D3D12\assets`와 `KoreanPatch_Backup`에만 씁니다. 예외로, 명령줄(`/install`, `/restore`)로 실행해 실패하면 임시 폴더에 `smb4ko_error.txt`를 남깁니다.
- 다른 프로그램을 여는 경우는 하나입니다. 파일이 맞지 않을 때 "예"를 누르면 Steam의 무결성 검사(`steam://validate/1487210`)를 엽니다.
- 관리자 권한을 요구하지 않습니다.

exe에 들어 있는 데이터는 [`work/payload.bin`](work/payload.bin) 하나이며, 한국어 텍스트와 글꼴, 그림 조각입니다. 실행 코드가 아닙니다. 만드는 코드는 [`tools/build.py`](tools/build.py)에 있습니다.

### 받은 파일 확인하기
| 파일 | MD5 | SHA-256 |
|---|---|---|
| `SMB4_Korean_Patch_v1.0.zip` | <!--zip:md5--><code>a234773768b4ec955362eb6ad60e81ab</code><!--/--> | <!--zip:sha256--><code>f80c2e4695f9a7937824c616b0e54fb959b13e6c72fbb892e9ef283a606dca9e</code><!--/--> |
| `SMB4_Korean_Patch.exe` | <!--exe:md5--><code>e0c85fbc72760436e0de448523926854</code><!--/--> | <!--exe:sha256--><code>c9d91c53363117a42acb03844f557b4d8be204a8d437293ebe098359ae70d5df</code><!--/--> |
| `tools/Installer.cs` | <!--src:md5--><code>d978b1fed60d19079ae1d4098b3a2340</code><!--/--> | <!--src:sha256--><code>cba52b2ec08e7c1c33b6f7e1e7b1d65fb34793e811c81d5363e809dcf229acd5</code><!--/--> |
| `work/payload.bin` | <!--payload:md5--><code>c202cd5be1a032cb2957485287345713</code><!--/--> | <!--payload:sha256--><code>3d748d73439287993fa99c98e458854fe29b8b31be3df6bb592f7cc0f3a0ed1b</code><!--/--> |

파일이 있는 폴더에서 명령 프롬프트를 열고 실행해 위 값과 비교하세요.

```
certutil -hashfile SMB4_Korean_Patch.exe MD5
certutil -hashfile SMB4_Korean_Patch.exe SHA256
```

값이 같으면 여기에 올린 파일과 같은 파일입니다. MD5는 일부러 같은 값을 만들 수 있는 오래된 방식이라 SHA-256도 함께 적었습니다.

### 직접 컴파일해서 비교하기
Windows에 들어 있는 C# 컴파일러를 쓰므로 설치할 것이 없습니다.

1. 이 저장소에서 Code > Download ZIP으로 소스를 받아 압축을 풉니다.
2. `compile.bat`을 실행합니다. 내용은 [`tools/compile.ps1`](tools/compile.ps1)에 있습니다.
3. `build\SMB4_Korean_Patch.exe`가 만들어지고 MD5와 SHA-256이 표시됩니다. 위 표의 값과 비교하세요.

원래 이 컴파일러는 빌드 시각과 임의의 모듈 ID를 넣기 때문에 같은 소스라도 MD5가 매번 달라집니다. `compile.ps1`은 이 두 값만 고정해 결과가 항상 같게 합니다. 배포본도 같은 스크립트로 만들었습니다.

배포본은 컴파일러 14.8.10001.0으로 만들었습니다. Windows 버전에 따라 컴파일러가 다르면 값이 다를 수 있습니다. 그때는 직접 컴파일한 exe를 그대로 쓰면 됩니다. 기능은 같습니다.

## 제거
설치기에서 "원본으로 복원"을 누르고 Steam 언어를 되돌립니다.

게임 폴더의 `KoreanPatch_Backup`은 복원할 때 필요하니 지우지 마세요. 이미 지웠다면 Steam에서 게임 우클릭 > 속성 > 설치된 파일 > "게임 파일 무결성 검사"를 하면 원본으로 돌아갑니다.

## 새 버전으로 바꾸기
새 설치기로 그냥 설치하면 됩니다. 이전 버전을 복원할 필요가 없고, 백업 폴더를 지웠어도 설치됩니다.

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
- `compile.bat`: exe를 직접 컴파일
- [`PROMPTS.md`](PROMPTS.md): 이 패치를 만든 프롬프트와 재현 방법

## 글꼴과 권리
글꼴은 [Pretendard](https://github.com/orioncactus/pretendard) (© 2021 Kil Hyung-jin, SIL Open Font License 1.1)를 사용했습니다. 게임 원본 파일은 들어 있지 않으며 정품 게임이 필요합니다. Super Mega Baseball, Metalhead, EA는 각 소유자의 상표이며 이 패치와 관련이 없습니다.

## 한국어 패치 목록
| 게임 | 한글 이름 | 공개한 날 | 최근 수정 |
|---|---|---|---|
| [Super Mega Baseball 4](https://github.com/moonhosang/kor-Super-Mega-Baseball-4) | 슈퍼 메가 베이스볼 4 | 2026-12-29 |  |
| [Field of Glory II](https://github.com/moonhosang/kor-Field-of-Glory-2) | 필드 오브 글로리 2 | 2026-12-30 |  |
| [Field of Glory II: Medieval](https://github.com/moonhosang/kor-Field-of-Glory-2-Medieval) | 필드 오브 글로리 2: 미디블 | 2026-12-30 |  |
| [Sengoku Jidai](https://github.com/moonhosang/kor-Sengoku-Jidai) | 전국시대 - 필드 오브 글로리 | 2026-12-30 |  |
| [Sonic Adventure DX](https://github.com/moonhosang/kor-Sonic-Adventure-DX) | 소닉 어드벤처 DX | 2026-12-30 |  |
| [Wizardry 8](https://github.com/moonhosang/kor-Wizardry-8) | 위저드리 8 | 2026-12-31 |  |
| [Stranger of Sword City](https://github.com/moonhosang/kor-Stranger-of-Sword-City) | 스트레인저 오브 소드 시티 | 2026-12-31 |  |
| [Mordheim: City of the Damned](https://github.com/moonhosang/kor-Mordheim) | 모드하임: 저주받은 자들의 도시 | 2026-12-31 |  |
| [METAL GEAR SOLID V: THE PHANTOM PAIN](https://github.com/moonhosang/kor-Metal-Gear-Solid-V) | 메탈기어 솔리드 V: 더 팬텀 페인 | 2026-12-31 | 2027-01-01 (v1.1) |
| [Warhammer: Vermintide 2](https://github.com/moonhosang/kor-Warhammer-Vermintide-2) | 워해머: 버민타이드 2 | 2026-12-31 | 2027-01-02 (v1.2.12) |
| [Heroes of Might & Magic III - HD Edition](https://github.com/moonhosang/kor-Heroes-3-HD) | 히어로즈 오브 마이트 앤 매직 3 HD | 2027-01-01 |  |
| [Mary Skelter Finale](https://github.com/moonhosang/kor-Mary-Skelter-Finale) | 신옥탑 메리스켈터 Finale | 2027-01-02 |  |
| [XenoShyft](https://github.com/moonhosang/kor-XenoShyft) | 제노쉬프트 | 2027-01-02 |  |
| [Heroes of Might and Magic III](https://github.com/moonhosang/kor-Heroes-of-Might-and-Magic-III) | 히어로즈 오브 마이트 앤 매직 III | 2027-01-02 |  |
| [Fell Seal: Arbiter's Mark](https://github.com/moonhosang/kor-Fell-Seal-Arbiters-Mark) | 펠 씰: 아비터의 표식 | 2027-01-03 |  |
| [The Witcher Adventure Game](https://github.com/moonhosang/kor-The-Witcher-Adventure-Game) | 위쳐 어드벤처 게임 | 2027-01-03 |  |
