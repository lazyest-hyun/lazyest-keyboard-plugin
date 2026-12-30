# Lazyest Keyboard

Apple Silicon Mac용 독립 한글 입력기입니다. **macOS 13 이상 · 미리보기** · [English](#english)

## 한글을 어떻게 쓰고 싶으세요?

- **한글만 입력하려면** 메뉴 막대의 입력 메뉴에서 **두벌식**을 선택하세요. 목록에 없으면 macOS 키보드 설정에서 두벌식을 추가하세요. 따로 설치할 필요가 없습니다.
- **오른쪽 ⌘로 전환하려면** [Lazyest Apps](https://github.com/lazyest-hyun/lazyest-apps-releases)의 **입력 → 한영 전환**에서 입력기 두 개를 고르고 **오른쪽 ⌘**를 켜세요. 입력 모니터링 권한을 요청할 수 있습니다. Apps는 Apple Silicon과 macOS 14 이상이 필요합니다. 기존 입력기를 그대로 쓸 수 있습니다.
- **Lazyest Keyboard로 한글을 조합하려면** 아래에서 시작하세요. macOS 13에서도 설치 앱을 직접 받을 수 있습니다. 기본 전환키는 **Shift + Space**입니다.

## 설치

Apple 메뉴의 **이 Mac에 관하여**에서 칩과 macOS 버전을 확인하세요. Intel Mac이나 macOS 12 이하에서는 이 파일을 사용하지 마세요.

1. 다음 중 **한 가지 방법**으로 설치 앱을 여세요.
   - **직접 받기** · [설치 ZIP 파일](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-Setup-0.1.0-build14-r1-arm64.zip)을 내려받고 압축을 풀어 **Lazyest Keyboard Setup**을 여세요. [미리보기 배포 파일과 체크섬](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/tag/v0.1.0-build14)에서 파일을 확인할 수 있습니다.
   - **Apps에서 열기** · **입력 → 한영 전환 → Lazyest Keyboard → 설치 앱 열기**로 가세요. 배포 안내에 나오는 **한글 입력** 메뉴가 보이면 거기서 **Lazyest Keyboard → 설치 앱 열기**를 선택하세요.
2. **설치하고 한글로 사용**을 누르면 현재 사용자 계정에 입력기를 설치하고 한글 입력 소스를 등록해 선택합니다. 확인 창의 앱과 요청을 살피고, 출처를 확인할 수 없으면 중단하세요.
3. 빈 문서에서 예시로 `한글`을 입력한 뒤 **Shift + Space**를 누르고 `abc`를 입력해 보세요. Apps에서 다른 전환키를 사용하려면 **입력 → 한영 전환**에서 Lazyest Keyboard를 선택하세요.

**목록에 안 보이면** 설치 앱에서 등록 상태를 다시 확인하세요. 첫 설치와 같은 빌드의 등록 복구만 지원합니다. 다른 버전을 덮어쓰지 않습니다.

## 제거

먼저 ABC 등 다른 입력기로 전환하세요. 시스템 설정의 키보드에서 Lazyest Keyboard 입력 소스를 제거한 뒤 홈 폴더의 `Library/Input Methods/Lazyest Keyboard.app`을 휴지통으로 옮기세요. Apps의 플러그인을 꺼도 macOS 입력기는 계속 사용할 수 있습니다.

## 배포 정보

0.1.0 build 14, 설치 앱 revision 1은 Developer ID로 서명하고 Apple 공증을 받은 미리보기입니다. 모든 키보드와 앱 조합에서 장시간 사용을 검증한 버전은 아닙니다.

한글 조합에는 libhangul을 동적 링크합니다. [libhangul 소스·한자 사전·라이선스·교체 방법](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-libhangul-build14.zip)은 배포 파일에 함께 제공합니다. LGPL 구성요소를 수정하고 디버깅하기 위한 역공학을 제한하지 않습니다.

## English

**Lazyest Keyboard is a Korean input method for Apple silicon Macs running macOS 13 or later. This is a preview.** Check your chip and macOS version in the Apple menu under **About This Mac**. This build does not run on Intel Macs.

- **Just typing Hangul?** Choose **2-Set Korean** from the Input menu. If it’s missing, add it in Keyboard settings. No download is needed.
- **Want to switch with Right ⌘?** In [Lazyest Apps](https://github.com/lazyest-hyun/lazyest-apps-releases#english), open **Input**, choose two input sources and enable **Right ⌘**. You may see a request for Input Monitoring. Apps requires macOS 14 or later on Apple silicon. You can keep your existing input sources.
- **Want to try Lazyest Keyboard?** You can use the standalone installer even on macOS 13. The default shortcut is **Shift + Space**.

### Install and try it

1. Open the installer **one** of these ways.
   - [Download the setup ZIP](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-Setup-0.1.0-build14-r1-arm64.zip), check the [preview files and checksums](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/tag/v0.1.0-build14), unzip it and open **Lazyest Keyboard Setup**.
   - If you already use Apps, open the installer from **입력 → 한영 전환 → Lazyest Keyboard → 설치 앱 열기** instead. If you see **한글 입력** as in the release notes, start there and choose **Lazyest Keyboard → 설치 앱 열기**.
2. Choose **설치하고 한글로 사용** to install for your account, register the input source and switch to it. Review any prompts. Stop if you cannot verify the source.
3. In a blank document, type `한글`, press **Shift + Space** and try `abc`. To use a different switch key in Apps, select Lazyest Keyboard under **입력 → 한영 전환**.

**Missing from the Input menu?** Recheck registration in Setup. It supports a first install and repairs registration for the same build. It leaves other versions in place.

### Remove it

Switch to another input source such as ABC. Remove Lazyest Keyboard from the input sources under Keyboard in System Settings. Then move `Library/Input Methods/Lazyest Keyboard.app` in your home folder to the Trash. Turning off the Apps plugin leaves the macOS input method installed.

### Preview details

Version 0.1.0 build 14, setup revision 1 is Developer ID signed and notarized by Apple. Long sessions across every keyboard and app combination have not been tested. Lazyest Keyboard dynamically links libhangul for Hangul composition. The [source, Hanja dictionary, license and replacement instructions](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/releases/download/v0.1.0-build14/Lazyest-Keyboard-libhangul-build14.zip) are available with the release. Reverse engineering to modify and debug the LGPL component is permitted.

## 도움말 · Help

[설치 ZIP 이름과 크기 · File name, bytes and SHA-256](keyboard-plugin.json)

공개 글에 입력 내용, 암호, 개인 문서, 원본 로그를 올리지 마세요. Keep typed text, credentials, personal documents and raw logs out of public reports.

[문제 제보와 제안 · Issues](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/issues/new/choose) · [보안 문제 비공개 제보 · Security](https://github.com/lazyest-hyun/lazyest-keyboard-plugin/security/advisories/new)
