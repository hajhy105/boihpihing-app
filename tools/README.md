# tools — 시즌2(전국 탐험) 작업 도구

게임 본체는 `app/src/explore/assets/index.html` 한 파일이다. 이 폴더는 그 파일을 만들고 확인할 때 쓰는 도구 모음이다. **앱 빌드에는 들어가지 않는다.**

## preview/ — 미리보기 만들기
- `python3 tools/preview/build_preview.py` → `tools/preview/preview_card.html`
- 게임 코드에 다음을 덧붙인 미리보기 전용 파일이다.
  - 잠금 해제(`preview_unlock.js`)
  - 가짜 낚시꾼(`preview_demo_users.js`)
  - 예시 게시글(`preview_demo_board.js`)
  - 붐비는 곳 예시 숫자(`preview_demo_hot.js`)
- **결과물은 앱에 넣지 않는다.** 가짜 유저는 미리보기에서만 쓰고 실제 서버에는 올리지 않는다.

## rules/ — 서버 규칙 (현재 게시본)
- `firestore.rules`: 닉네임 `nicks`, users `eq` 포함. 2026-12-14 게시.
- `rtdb_rules.json`: 채널 `cs`, 수온 `sst` 등.
- `storage.rules`: 게시판 사진.
- `history/`: 예전 버전. 규칙을 바꾸면 Firebase 콘솔에서 게시해야 하며, 게시는 사장님 확인 후에 한다.

## modules/ — 게임에 넣은 코드 조각 (참고용 원본)
- 이미 `index.html`에 합쳐져 있다. 고칠 때는 `index.html`을 직접 고친다.
- `hot.js`: 붐비는 곳
- `inv_rework.js`: 내 장비 정리
- `econ_fix.js`: 가격 인하·점수 해금
- `channel.js`: 지역 채널
- `haeru.js`: 해루질. ⏸️ 보류, **게임에는 빠져 있음**.

## tests/ — 화면 검사 (Playwright)
- 크롬과 playwright로 360×740 터치 화면을 띄워 확인한 스크립트들이다.
- 경로(`/home/claude/s2/...`, `/tmp/...`)는 작업 당시 기준이라, 쓸 때 고쳐서 쓴다.

## patch/ — 예전에 코드를 한꺼번에 고칠 때 쓴 스크립트 (기록용)
- `fresh/`: 민물낚시 추가
- `farm/`: 양식장 시안

## assets/ — 그림·음악 원본
- `icon/`: 시즌2 앱 아이콘 B안 원본, 적응형 아이콘 만드는 `adapt.py`, 캐릭터 정면 그림들
- `landmarks/`: 첫 화면 지역 명소 도트 그림
- `bgm/`: 배경음악 악보(`songs.js`)와 시험 페이지

## store/ — Play 스토어 자료 원본
- `v1/`: 첫 스토어 등록 때 쓴 설명문, 그래픽 이미지(1024×500), 스크린샷과 촬영 스크립트
- `v2/`: 지금 게시된 스크린샷 8장(`final/`), 촬영 스크립트 `shots.py`, 설명문
  - 올린 그대로의 사본은 `docs/store/explore_v2/`에 있다.

## 비밀값
- 업로드 키, 기상청·해양조사원 인증키는 **절대 이 저장소에 넣지 않는다.**
- 비밀값은 GitHub Secrets(`UPLOAD_KEYSTORE_B64`, `UPLOAD_KEYSTORE_PASSWORD`, `KMA_API_KEY`)에만 둔다.
