# 데이 트레이더 스킬

출처: https://github.com/Jakeschincariol/day-trader-skill (MIT, v2.0.0, 커밋 3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd)
라이선스 원문: `LICENSE-day-trader-skill`

`trader-*` 폴더 11개를 원본 그대로 복사했습니다. 이 저장소에서 Claude Code를 열면 `/trader-scanner`, `/trader-news`, `/trader-entry`, `/trader-exit`, `/trader-timemachine`, `/trader-budget`, `/trader-risk`, `/trader-broker`, `/trader-alerts`, `/trader-analyst`, `/trader-pelosi` 명령으로 쓸 수 있습니다.

- 미국 주식(NYSE/Nasdaq)만 지원합니다. 한국 주식(코스피·코스닥)은 지원하지 않습니다.
- 투자 조언이 아닙니다. 주문은 기본값이 모의투자이고, 사용자가 직접 승인해야만 들어갑니다.
- 실행 결과는 `trader/` 폴더에 저장되며, git에는 올라가지 않도록 제외해 두었습니다.

# 데이 트레이더 스킬 KR (국내 주식)

출처: https://github.com/sinkytiger/day-trader-skill-kr (MIT, v0.18.0, 커밋 2e8427dd554e6d2dfd32b80799bdbea25b90eece)
라이선스 원문: `LICENSE-day-trader-skill-kr`, `LICENSES-day-trader-skill-kr/`

`trader-kr-*` 폴더 17개와 공통 모듈 `krcommon/`, 분석 에이전트(`.claude/agents/trader-kr-analyst.md`)를 원본 그대로 복사했습니다. "오늘 장 봐 줘"처럼 말하거나 `/trader-kr-today` 같은 명령으로 씁니다.

- 코스피·코스닥 전용입니다. 실제 시세를 보려면 토스증권 Open API 키가 필요하고, 없으면 합성 종목 데모만 돌아갑니다.
- 키는 본인 터미널에서 `python krcommon/keys.py toss` (선택: `dart`, `krx`)로 등록합니다. 채팅에 붙여 넣지 마세요.
- 주문은 한국투자증권 모의투자 계좌로만, 세 번 승인한 뒤에 나갑니다. 투자 조언이 아닙니다.
- 실행 결과는 `trader-kr/`에 저장되며 git에는 올라가지 않습니다.

# Google Flow 나노바나나 이미지 (`flow-nanobanana`)

OpenCLI(https://github.com/jackwener/opencli)로 **내 PC의 로그인된 크롬**을 조작해서 Google Flow(labs.google/fx/tools/flow)를 열고, Nano Banana Pro 또는 Nano Banana 2로 그림을 만들어 **원본 크기**로 `flow-images/`에 받습니다. 받은 파일의 가로×세로 픽셀도 확인합니다.

**처음 한 번만 준비 (내 PC에서)**
1. Node.js 20.18.1 이상을 설치한 뒤 `npm install -g @jackwener/opencli`
2. 크롬 웹 스토어에서 **OpenCLI** 확장 설치
3. 크롬에서 labs.google 에 로그인
4. `opencli doctor`로 연결 확인

**사용 예:** "플로우로 노을 지는 바닷가 고양이 그림 만들어 줘, 16:9로", "나노바나나 2로 로고 시안 2장"

- 크롬이 있는 내 PC의 Claude Code에서만 동작합니다. 클라우드 세션에서는 안 됩니다.
- 비밀번호는 입력하지 않습니다. 로그인 화면이 나오면 직접 로그인해 달라고 멈춥니다.
- 다시 만들기나 업스케일처럼 크레딧이 더 드는 동작은 먼저 묻습니다.
- 결과 이미지는 `flow-images/`에 저장되며 git에는 올라가지 않습니다.
