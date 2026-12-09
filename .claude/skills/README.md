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
