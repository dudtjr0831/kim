---
name: flow-nanobanana
description: >-
  Google Flow 나노바나나 이미지 만들기. OpenCLI(opencli browser)로 사용자가 이미
  로그인한 크롬에서 Google Flow(labs.google/fx/tools/flow)를 열고, 이미지 모드에서
  Nano Banana Pro(기본) 또는 Nano Banana 2로 프롬프트대로 그림을 만든 뒤, 다운로드
  메뉴의 "원본 크기"로 받아 ./flow-images/ 에 저장하고 실제 가로×세로 픽셀을
  확인한다. 메뉴로 못 받으면 이미지 원본 주소를 직접 받아 저장한다. 비밀번호는
  입력하지 않고, 요청한 장수만 만든다. 사용자가 "플로우로 그림 만들어 줘",
  "나노바나나로 이미지 만들어 줘", "Flow 이미지 원본으로 받아 줘", "구글 플로우에서
  그려 줘", "make an image in Google Flow", "nano banana image", "download the Flow
  image at original size" 라고 하면 쓴다.
allowed-tools: Bash(opencli:*), Bash(python3:*), Bash(mv:*), Bash(ls:*), Bash(mkdir:*), Read, Write
---

# Google Flow 나노바나나 이미지 만들기 (OpenCLI)

사용자 PC의 **로그인된 크롬**을 OpenCLI로 조작해서 Flow에서 그림을 만들고 **원본 크기**로 받는다.
이 스킬은 사용자 PC에서 돌아가는 Claude Code에서만 쓸 수 있다. 크롬이 없는 클라우드 환경에서는 안 된다.

## 입력

| 항목 | 기본값 |
|---|---|
| 프롬프트 | 필수. 사용자가 말한 그대로 쓰고, 고치지 않는다. |
| 모델 | Nano Banana Pro. 사용자가 "2", "빠른"이라고 하면 Nano Banana 2 |
| 화면 비율 | Flow 기본값. 사용자가 16:9, 9:16, 1:1 같은 값을 말하면 그 값 |
| 장수 | Flow 기본값. 사용자가 말하면 그 수 |
| 저장 폴더 | 현재 작업 폴더의 `flow-images/` |

## 0. 준비 점검

```sh
opencli doctor
```

- `opencli`가 없으면 멈추고 설치 방법을 알려 준다.
  - `npm install -g @jackwener/opencli` (Node.js 20.18.1 이상 필요)
  - 크롬 웹 스토어에서 **OpenCLI** 확장을 설치한다.
  - `opencli doctor`로 다시 확인한다.
- 크롬 프로필이 여러 개면 `opencli profile list`를 보여 주고, 어느 프로필을 쓸지 묻는다. 고른 프로필은 이후 명령마다 `--profile <이름>`으로 붙인다.

## 1. Flow 열기

```sh
opencli browser open https://labs.google/fx/tools/flow --session flow
opencli browser state --session flow
```

- 로그인 화면이나 "Sign in" 버튼이 보이면 **멈춘다.** 사용자에게 크롬에서 직접 로그인해 달라고 한다. 아이디와 비밀번호는 절대 입력하지 않는다.
- 첫 화면이면 "New project" / "새 프로젝트"를 눌러 들어간다. 사용자가 프로젝트를 지정했으면 그 프로젝트를 연다.
- 버튼 이름과 위치는 외워 두지 말고 **매번 `state`나 `find`로 찾는다.** Flow 화면은 자주 바뀐다. 예:
  `opencli browser find --role button --name "New project" --session flow`
- 무엇을 눌러야 할지 모르겠으면 `opencli browser screenshot --session flow`로 화면을 보고 판단한다.

## 2. 이미지 모드, 모델, 설정

1. 생성 방식에서 이미지 모드를 고른다. 이름은 "Create Image", "Images", "이미지 만들기" 같은 식이다.
2. 설정(톱니바퀴 또는 모델 이름 버튼)을 열고 모델을 **Nano Banana Pro** 또는 **Nano Banana 2**로 맞춘다.
3. 화면 비율과 장수를 사용자가 말한 값으로 맞춘다. 말하지 않았으면 그대로 둔다.
4. 고른 모델 옆에 **크레딧 표시가 있으면** 생성하기 전에 사용자에게 "크레딧 N개가 듭니다. 만들까요?"라고 한 번 묻는다. 0 크레딧이면 묻지 않는다.

## 3. 프롬프트 입력과 생성

```sh
opencli browser fill <프롬프트 칸 ref> "<프롬프트>" --session flow
opencli browser click <생성 버튼 ref> --session flow
```

- 프롬프트 칸은 `state`에서 textbox나 textarea로 보인다. `fill`이 값을 확인하지 못하면 `click`으로 칸을 누른 뒤 `type`으로 입력한다.
- 생성 버튼은 보통 화살표나 "Create" / "생성" 버튼이다. 줄바꿈이 필요 없는 프롬프트라면 `keys Enter`도 된다.
- 생성은 **한 번만** 누른다. 결과가 마음에 들지 않아 다시 만들 때는 먼저 사용자에게 묻는다.

## 4. 결과 기다리기

- `opencli browser wait --help -f json`으로 옵션을 확인하고, 새 결과 이미지가 나타날 때까지 기다린다. 최대 3분.
- 진행 중(퍼센트나 로딩 표시)이면 30초마다 `state`나 `screenshot`으로 확인한다.
- 다음 경우에는 그 문구를 그대로 사용자에게 알리고 멈춘다.
  - "정책 위반", "생성할 수 없음" 같은 오류가 난 경우. 프롬프트는 마음대로 바꾸지 않는다.
  - 크레딧이 부족한 경우.
- 시작하기 전의 결과 이미지 수를 세어 두고, **새로 생긴 이미지만** 받는다.

## 5. 원본 크기로 받기

### 기본 방법: 다운로드 메뉴

1. 결과 이미지를 연다. 클릭하면 크게 보는 화면이 열린다. 이미지 위에 마우스를 올리기만 하면 되는 경우도 있다.
2. 다운로드 버튼(아래 화살표, "Download" / "다운로드")을 누른다.
3. 크기 메뉴가 나오면 **"Original size" / "원본 크기"**(보통 1K)를 고른다.
   - 2K, 4K "Upscaled"는 사용자가 원할 때만 고른다. 업스케일은 실패하는 경우가 있다.
4. 내려받기가 끝날 때까지 기다린다.
   ```sh
   opencli browser wait download --session flow
   ```
   결과에 파일 경로가 나오면 그 경로를 쓴다. 안 나오면 크롬 다운로드 폴더(보통 `~/Downloads`)에서 방금 생긴 이미지 파일을 찾는다.
5. 파일을 저장 폴더로 옮긴다. 이름은 `YYYYMMDD-HHMMSS-<프롬프트 앞 3~5 단어, 영문·숫자·하이픈>.<원래 확장자>`로 바꾼다.
   ```sh
   mkdir -p flow-images && mv "<받은 파일>" "flow-images/<새 이름>"
   ```

### 예비 방법: 이미지 원본 주소로 직접 받기

다운로드 메뉴를 찾지 못하거나 내려받기가 실패할 때만 쓴다.

1. 결과 `<img>`의 주소와 원래 크기를 읽는다.
   ```sh
   opencli browser eval "JSON.stringify([...document.images].filter(i=>i.naturalWidth>=256).map(i=>({src:i.currentSrc||i.src,w:i.naturalWidth,h:i.naturalHeight})))" --session flow
   ```
2. 새로 생긴 이미지를 고른다. 주소가 `googleusercontent.com`이고 끝에 `=w512`, `=s1024-…` 같은 크기 표시가 붙어 있으면, 그 부분을 `=s0`로 바꾼 주소가 원본이다. 크기 표시가 없으면 주소를 그대로 쓴다.
3. 같은 탭 안에서 받아 base64로 꺼낸 뒤 파일로 저장한다. 로그인 쿠키가 필요해서, 바깥에서 `curl`로 받으면 안 된다.
   ```sh
   opencli browser eval "(async()=>{const r=await fetch('<원본 주소>',{credentials:'include'});const b=await r.blob();const d=await new Promise(ok=>{const f=new FileReader();f.onload=()=>ok(f.result);f.readAsDataURL(b)});return d})()" --session flow > /tmp/flow-eval.json
   python3 .claude/skills/flow-nanobanana/scripts/save_image.py --from-eval /tmp/flow-eval.json --out "flow-images/<새 이름>"
   ```
   - `--out`의 확장자는 스크립트가 실제 파일 형식에 맞게 고친다.
   - 임시 파일 `/tmp/flow-eval.json`은 저장이 끝나면 지운다.

## 6. 원본이 맞는지 확인

```sh
python3 .claude/skills/flow-nanobanana/scripts/save_image.py --size "flow-images/<새 이름>"
```

- 출력되는 가로×세로를 5단계 예비 방법의 `naturalWidth`×`naturalHeight`, 그리고 Flow가 보여 주는 해상도와 비교한다.
- 받은 파일이 더 작으면 미리보기를 받은 것이다. "원본이 아님"이라고 알리고, 다른 방법(메뉴 ↔ 직접 받기)으로 한 번 더 받는다.

## 7. 마무리

```sh
opencli browser close --session flow
```

사용자에게 알릴 것:
- 저장 경로
- 파일 크기와 가로×세로 픽셀
- 쓴 모델
- 쓴 크레딧(표시됐을 때만)

## 규칙

- 아이디, 비밀번호, 결제 정보는 절대 입력하지 않는다. 로그인이나 결제 화면이 나오면 사용자에게 넘긴다.
- 사용자가 요청한 장수만 만든다. 다시 만들기, 업스케일, 영상 만들기처럼 크레딧이 더 드는 동작은 먼저 묻는다.
- 프롬프트는 사용자가 쓴 그대로 넣는다. 번역하거나 다듬어야겠다 싶으면 먼저 묻는다.
- 실존 인물을 사칭하는 이미지, 다른 사람의 사진을 무단으로 변형하는 요청은 만들지 않는다.
- OpenCLI 명령의 `ok:false` 결과는 `error.hint`를 읽고 대응한다. 같은 쓰기 동작(생성 클릭)을 확인 없이 되풀이하지 않는다. `error.outcome`이 `unknown`이면 화면부터 확인한다.
