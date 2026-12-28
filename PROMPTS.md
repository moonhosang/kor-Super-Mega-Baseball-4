# 프롬프트와 재현 방법

이 패치는 [Claude Code](https://claude.com/claude-code)(Claude Opus 5.6)와 대화하며 만들었습니다. 사용한 프롬프트와 다시 만드는 방법을 그대로 남깁니다.

재현에는 두 가지가 있습니다.

| 방법 | 결과 |
|---|---|
| **A. 저장소의 번역문으로 다시 빌드** | 배포본과 **MD5까지 같은 exe**가 나옵니다 |
| **B. 프롬프트로 번역부터 새로 하기** | 같은 방식의 한국어 패치가 나오지만, AI의 답은 매번 달라 **번역 문장과 MD5는 달라집니다** |

## A. 똑같은 파일 다시 만들기

준비물: Windows, Python 3.12, 정품 게임(Steam 빌드 17068112, 패치하지 않은 원본 상태), [Pretendard 1.309](https://github.com/orioncactus/pretendard/releases/tag/v1.3.9)의 `Pretendard-SemiBold.otf`와 `Pretendard-Black.otf`

```
git clone https://github.com/moonhosang/kor-Super-Mega-Baseball-4
cd kor-Super-Mega-Baseball-4
pip install -r requirements.txt
```

글꼴 두 개를 `fonts/pretendard/`에 넣고 실행합니다.

```
python -X utf8 tools/rebuild.py "C:\Program Files (x86)\Steam\steamapps\common\Super Mega Baseball 4"
```

`build\SMB4_Korean_Patch.exe`가 만들어지고 MD5가 출력됩니다. README의 값과 비교하세요. 게임 폴더는 읽기만 합니다.

exe만 확인하려면 Python과 게임 없이 `compile.bat`만 실행하면 됩니다.

| 순서 | 도구 | 하는 일 |
|---|---|---|
| 1 | `extract.py` | 게임이 원본인지 SHA-256으로 확인하고 영어/일본어 텍스트 7,364개를 꺼냄 |
| 2 | `split.py` | 약관을 빼고 중복을 합쳐 7,013개로 만든 뒤 7묶음으로 나눔 |
| 3 | `qa.py` | 변수, 태그, 누락, 금지 문자 검사 |
| 4 | `mkimg.py`, `mkchem.py` | 도움말 그림의 글자를 한국어로 다시 그림 |
| 5 | `mkfont.py`, `build.py` | 일본어 한자 자리에 한글 글꼴을 넣고 `work/payload.bin` 생성 |
| 6 | `compile.ps1` | 설치기 컴파일 |

## B. 프롬프트로 처음부터 만들기

### B-1. 한 번에 쓰는 프롬프트

아래 "실제 대화"의 요구와 작업하면서 정해진 기준을 하나로 정리한 것입니다. 게임 폴더에서 Claude Code를 열고 붙여 넣으세요.

```
이 폴더의 Super Mega Baseball 4(Steam)용 한국어 패치를 만들어줘. 누구나 쓸 수 있어야 해.

[번역]
- 야구 게임이라는 점을 감안해 KBO 중계와 야구 기사에서 쓰는 자연스러운 용어로 옮긴다. 번역투와 일본식 표현은 쓰지 않는다.
- 먼저 용어집과 문체 규칙(GLOSSARY.md)을 만들고 모든 번역이 그것을 따르게 한다.
- 텍스트를 묶음으로 나눠 번역하고, {0} 같은 변수와 [color=...] 같은 태그의 보존, 누락, 폰트에 없는 글자를 스크립트로 검사한다.
- 묶음 사이의 용어를 마지막에 통일한다. 능력치는 파워/컨택/주력/수비처럼 한 화면에서 영어와 섞이지 않게 한다.
- 약관과 개인정보 문서, 선수 이름은 영어 원문으로 둔다.

[방식]
- 게임에 한국어 항목이 없으므로 일본어(ja-JP) 자리를 한국어로 바꾼다. 사용자는 Steam 언어를 일본어로 바꾼다.
- 글꼴은 게임에서 많이 쓰는 Pretendard를 쓰고, 게임 글꼴의 한자 자리에 한글을 넣는다.
- 글자가 그려진 도움말 그림도 한국어로 바꾼다.
- 게임 실행 파일은 수정하지 않고, 배포물에 게임 원본 파일을 넣지 않는다.

[설치기]
- 추가 설치 없이 실행되는 Windows exe 하나로 만들고, 설치와 원본 복원을 지원한다.
- 압축을 푼 위치, 상위 폴더, 그 위 폴더, Steam 라이브러리 순으로 게임을 찾고, 찾았는지 화면에 분명히 표시한다.
- 어떤 버전의 패치가 깔려 있든, 백업이 있든 없든 그대로 설치돼야 한다. 입력 대신 완성된 결과의 해시를 검사한다.
- 이미 패치된 파일을 원본으로 백업하지 않는다. 지원하지 않는 게임 버전이면 아무것도 바꾸지 않고 멈춘다.
- 같은 소스를 컴파일하면 항상 같은 MD5가 나오게 한다.

[검증]
- 실제 게임 폴더가 아닌 복사본에서 새 설치, 재설치, 다른 버전 위에 설치, 백업 삭제 후 설치, 복원을 시험하고 파일 해시로 비교한다.

[문서]
- 사진이 있는 사용법.html과 README를 만든다. 사진에서 내 Steam 아이디와 개인 정보는 가린다.
```

### B-2. 번역에 쓴 프롬프트 (폴더 경로만 바꾼 원문)

텍스트를 7묶음으로 나눠 AI 작업자 7개에 동시에 맡겼습니다. `N`과 파일 이름의 숫자만 1~7로 바꿨습니다. 작업자는 모두 [GLOSSARY.md](GLOSSARY.md)를 먼저 읽습니다.

```
You are a top-tier English→Korean game localizer and KBO baseball expert, translating Super Mega Baseball 4 UI text for a fan patch. Work in <저장소 폴더>. First read GLOSSARY.md completely (style guide + glossary; binding, never deviate from its terms). Your chunk is N=1: work/chunk1.txt, each line `id<TAB>key<TAB>JSON-encoded English`. The key gives the UI context, use it. Read all of it in pages. Translate EVERY line yourself by hand (no machine translation, no script-generated text, no skipping); write natural Korean a baseball fan would expect. Pure format strings, player/person names and debug/asterisk strings stay as-is. Output: Write tool files work/ko1_01.json, work/ko1_02.json, ... (about 200 entries each), each a valid UTF-8 JSON object {"id": "Korean"}, with \n and quotes JSON-escaped. Write only those files. Then run `python -X utf8 tools/qa.py 1` from that folder and fix until missing 0 and errors 0 (only leave an error if it is a genuine false positive, and report it). Finally skim your output once for glossary consistency. Do not touch the game folder, do not spawn agents. Report briefly in Korean: counts, QA result, and any term you had to decide that is missing from the glossary (English → Korean).
```

그 뒤 `tools/unify.py`로 묶음 사이의 용어를 통일했습니다(`work/fix.json`). 화면에 따라 달라야 하는 번역은 `work/keyfix.json`에 있습니다.

### B-3. 실제 대화 (사용자 메시지)

오타까지 그대로 옮겼습니다. 첨부 사진은 설명으로 바꾸고 Steam 아이디는 가렸습니다.

1. 한패를 만들고 싶어
2. 누구라도 쓰게끔. 최적의 방안을 니가 검토해서 결과를 내놔
3. 용어 어휘 등등은 일관성있게. 번역가의 최고의 방식과 도구를 사용해라.
4. 폰트가 필요하다면 요새 게임밍에서 가장 인기 폰트 쓰면되고
5. 문장과 용어 단어 어휘는 야구게임을 감안.
6. (사진: 설치 중인 설치기 화면)
7. 사용법 html만들어
8. (사진 2장: Steam 속성과 언어 설정) 이걸 포함시켜
9. https://github.com/moonhosang?tab=repositories 여기에 올려 Super Mega Baseball 4 - kor
10. (kor)을 앞에두기로하자
11. (사진) html에 이것도 넣어 그리고 (사진 2장) 로컬파일탐색 (사진) 여기에 압축을 해제하기로하자. 그럼 패치파일을 바로 패스로 인지하게끔도 해줘야해
12. https://github.com/moonhosang/kor-Super-Mega-Baseball-4 (사진)
13. README에도 사용법 사진 넣어줘. 사용법 html도 추가해
14. (사진 3장: 게임 화면) 이것도 넣되 (Steam 아이디) 내 아이디는 안보이게 html하고 REAME md
15. 응 전부
16. 1.0으로 올려 아직 공개하지도 않았으니
17. (사진 3장: 설치기 실행과 Windows 보호 화면) 이것도 index html에 넣어야하겠는데 README랑?
18. (사진) 현재경로, 바로 상위, 상위의상위 이렇게 3군대를 더 찾아줘
19. (사진: 설치기 화면) 안찾아지는데?
20. (사진: "게임 파일이 이 패치가 지원하는 버전과 다릅니다") 이건뭔데?? 아까 1.0에서 1.1로 우리가 하면서 벌어진거같은데?
21. 1.0->1.1 같이 버전업을 해도 작동하도록 해야해. 안그래? 백업이 없어도 작동하게 해야하고 . 암튼 패치를 1.0으로 하던 1.1로 하던 2.0이 나오돈 패치하면 그냥되야해.
22. 1.0으로 해라 이번것도 아직 publish된게 아니니
23. index.html reame에 exe 걱정이 있을테니 소스코드와 컴파일 MD5를 상세히 설명해라
24. 프롬프트도 넣어놔 우리가 했던 그대로를 재현가능한
