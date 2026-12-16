# Discord App Access

Discord의 데스크톱 앱 두 가지, 새 앱(Phoenix)과 이전 앱을 NVDA로 사용할 수 있게 합니다. Discord의 모든 언어에서 작동합니다. NVDA 2025.1 이상이 필요합니다.

## 키

이 키는 Discord에서만 작동합니다. NVDA의 입력 제스처에서 Discord 범주로 변경할 수 있습니다.

- NVDA+F5: 창 전체를 다시 읽습니다(새 앱).
- NVDA+F7: 제목, 링크, 버튼 및 기타 요소의 목록(새 앱).
- Escape: 현재 대화 상자를 닫습니다. 메시지 입력란에서는 탐색 모드로 돌아갑니다.
- Ctrl+End: 메시지 목록에서 위로 스크롤한 후 가장 최근 메시지로 돌아갑니다.
- Applications 또는 Shift+F10: 현재 요소의 메뉴. 철자가 틀린 단어에서는 수정 제안.
- NVDA+alt+f: 메시지 입력란의 맞춤법 오류를 나열합니다.
- NVDA+alt+p: 음성 채널에서 핑을 말합니다.
- Ctrl+Shift+M 및 Ctrl+Shift+D: 마이크와 소리를 위한 Discord 키. NVDA가 바뀐 내용을 말합니다.
- Ctrl+6: 이 키가 "-"를 입력하는 키보드(프랑스어 AZERTY)에서 6번째 서버를 엽니다.
- NVDA+alt+m: 마지막 메뉴 옵션으로 돌아갑니다(이전 앱).
- NVDA+alt+r: 현재 요소에 대한 보고서를 저장합니다.

## 새 앱

- 탐색 모드는 웹 페이지처럼 작동합니다. 화살표 키, 빠른 탐색 키(메시지는 H, 영역은 D, 버튼은 B, 링크는 K, 편집 필드는 E, 목록 항목은 I), 활성화는 Enter.
- 페이지가 Discord를 자동으로 따라갑니다. 새 메시지, 채널 변경.
- 채널 맨 위에 도달하면 이전 메시지가 로드됩니다. 긴 목록(친구, 멤버)은 끝에 도달하면 로드됩니다.
- 서버나 다이렉트 메시지에서 Enter를 누르면 열립니다. 채널 범주에서는 접거나 펼칩니다.
- 철자가 틀린 단어는 입력하는 동안 NVDA의 오류 소리가 납니다.
- 마이크와 소리는 스위치입니다. X를 눌러 이동합니다.

## 이전 앱

- 상황에 맞는 메뉴는 전체가 읽힙니다. 사용자 볼륨 슬라이더에서는 왼쪽과 오른쪽으로 볼륨을 바꾸고, 위와 아래로 메뉴를 이동합니다.
- 서버 목록은 자동으로 포커스 모드로 전환됩니다.

## 업데이트

하루에 한 번, 추가 기능이 GitHub에서 새 버전을 확인하고 설치하기 전에 묻습니다. 추가 기능 스토어에서 설치한 경우에는 확인하지 않습니다.

## 문제 보고

문제가 발생하는 요소에서 NVDA+alt+r을 누르십시오. 보고서는 `%APPDATA%\nvda\discordAppAccess-reports`에 저장됩니다. 이름이 포함될 수 있으므로 공유하기 전에 읽어 보십시오. 설명과 함께 [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues)로 보내십시오.

질문, 아이디어, 의견은 [토론](https://github.com/Naxedim/DiscordAppAccess/discussions)에 남겨 주세요.

## 라이선스

GNU General Public License version 2. 작성자: Naxedim.
