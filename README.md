# Lazyest Keyboard

Apple Silicon Mac에서 쓰는 독립 한글 입력기입니다. macOS 13 이상에서 설치할 수 있습니다.

[설치 앱 다운로드](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-Setup-0.1.0-build14-r1-arm64.zip) · [미리보기 배포 파일과 체크섬](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/tag/v0.1.0-build14)

## 설치

Lazyest Apps에서 **입력 → 한영 전환 → Lazyest Keyboard → 설치 앱 열기**를 선택하세요. 직접 내려받았다면 압축을 풀고 **Lazyest Keyboard Setup**을 여세요.

**설치하고 한글로 사용**을 누르면 현재 사용자 계정에 입력기를 설치하고 한글 입력 소스를 등록해 선택합니다. macOS에서 확인을 요청하면 내용을 확인하고 승인하세요. 기본 한영 전환키는 Shift + Space입니다. Apps에서 다른 전환키를 쓰려면 **입력 → 한영 전환**에서 Lazyest Keyboard를 선택하세요.

이 버전은 첫 설치와 같은 빌드의 등록 복구를 지원합니다. 다른 버전은 덮어쓰지 않습니다. 기존 입력기는 그대로 유지됩니다. 등록이 늦어질 때는 설치 앱에서 다시 확인하세요.

## 제거

먼저 ABC 등 다른 입력기로 전환하세요. 시스템 설정의 키보드에서 Lazyest Keyboard 입력 소스를 제거한 뒤 홈 폴더의 `Library/Input Methods/Lazyest Keyboard.app`을 휴지통으로 옮기세요. Apps의 플러그인을 꺼도 macOS 입력기는 계속 사용할 수 있습니다.

## 배포 정보

0.1.0 build 14, 설치 앱 revision 1은 Developer ID로 서명하고 Apple 공증을 받은 미리보기입니다. 모든 키보드와 앱 조합에서 장시간 사용을 검증한 버전은 아닙니다.

한글 조합에는 libhangul을 동적 링크합니다. [libhangul 소스·한자 사전·라이선스·교체 방법](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-libhangul-build14.zip)은 배포 파일에 함께 제공합니다. LGPL 구성요소를 수정하고 디버깅하기 위한 역공학을 제한하지 않습니다.

[문제 제보와 제안 · Issues](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/issues/new/choose) · [보안 문제 비공개 제보 · Security](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/security/advisories/new)
