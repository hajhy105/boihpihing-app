# 보이흐피힝: 전국 낚시 탐험 — iOS 앱

안드로이드와 **같은 게임 파일**(`app/src/explore/assets/index.html`)을 WKWebView로 띄우는 아이폰 앱이다.
게임을 고치면 그 파일 하나만 고치면 되고, iOS는 빌드할 때 자동으로 복사해 넣는다.

## 맥에서 처음 열기
1. Xcode 16 이상을 설치하고, `brew install xcodegen`을 실행한다.
2. 저장소를 받은 뒤 `cd ios && xcodegen`을 실행하면 `Boihpihing.xcodeproj`가 생긴다.
3. Xcode로 열고 **Signing & Capabilities**에서 애플 개발자 팀을 고른다.
   - 번들 ID: `com.boihpihing.explore`
4. 아이폰을 연결하고 ▶ 실행한다.
5. App Store에 올릴 때는 **Product › Archive** → **Distribute App** → **App Store Connect**를 고른다.

## 구조
| 파일 | 하는 일 |
|---|---|
| `project.yml` | XcodeGen 설정. 버전 11.16 (빌드 45), iOS 15+, 아이폰 세로 전용 |
| `Boihpihing/GameViewController.swift` | 게임 화면(WKWebView). 노치 여백, 진동, 시작할 때 흰 화면 번쩍임 방지, 바깥 링크는 사파리로 연다. 확대(두 번 탭·두 손가락)·글자 선택·길게 누르기 메뉴를 막아 앱처럼 동작 |
| `Boihpihing/LocalSchemeHandler.swift` | `app://localhost/index.html` 주소로 게임 파일을 제공한다. `file://`보다 기록(localStorage)이 안전하게 남는다 |
| `Boihpihing/Info.plist` | 앱 이름 「보이흐피힝」, 시작 화면 색, 사진·카메라 권한 문구(게시판 사진용) |
| `fonts/` | 게임 글꼴 Jua·Gowun Dodum(SIL OFL)과 `fonts.css`. 빌드할 때 `www/fonts`로 복사되고, Google Fonts 요청은 막는다 |
| `Boihpihing/Assets.xcassets` | 앱 아이콘 1024(시즌2 B안), 시작 화면 색 `#1B5876` |

## 안드로이드와 다른 점
안드로이드 전용 기능은 게임이 알아서 대체한다.

| 기능 | 아이폰에서 |
|---|---|
| 기상청 날씨 (`NativeNet.kma`) | Open-Meteo 날씨로 대체 |
| 해양조사원 수온 (`NativeNet.sea`) | 지역 평년 수온으로 대체 |
| 진동 (`NativeHaptic`) | 아이폰 햅틱(톡 치는 느낌)으로 바꿔 끼움 |
| 노치 여백 (`AppSafe`) | `safeAreaInsets` 값을 넘겨 줌 |
| 광고 (`AndroidAds`) | 아직 없음. 넣으려면 iOS용 AdMob SDK를 따로 붙여야 함 |
| 뒤로가기 버튼 | 아이폰에는 없음. 게임 화면의 ← 버튼을 쓴다 |

- 맥 사파리 › 개발자용 메뉴에서 아이폰 속 게임을 디버깅할 수 있다(iOS 16.4+).

## 확인
- GitHub Actions `ios-build`: 푸시할 때마다 맥 서버에서 서명 없이 시뮬레이터용으로 빌드해 컴파일이 되는지 확인한다.

## 출시 전 할 일
- 애플 개발자 프로그램 가입 (연 99달러)
- App Store Connect에 앱 만들기 (번들 ID `com.boihpihing.explore`)
- 개인정보 「영양 성분표」 작성: 안드로이드 데이터 보안 답변과 같게
- 스크린샷: 6.9인치(1320×2868) 등
- Firebase API 키에 웹 주소 제한이 걸려 있다면 `app://localhost` 허용 확인
