<div align="center">

# 모두의 앱

Windows·macOS·Android 무료 오픈소스 앱

<a href="https://modu.life-debugging.com"><img src="assets/btn-site.svg" alt="다운로드 사이트" height="36"></a>

</div>

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-pdf"><img src="src/icons/pdf.png" alt="" width="72"><br><b>모두의 PDF</b></a><br><br>PDF 보기, 합치기, 나누기, 개인정보 가리기를 내 PC 안에서 합니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases?q=Mac&expanded=true"><img src="assets/btn-mac.svg" alt="Mac 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases?q=Android&expanded=true"><img src="assets/btn-apk.svg" alt="Android 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-zip"><img src="src/icons/zip.png" alt="" width="72"><br><b>모두의 ZIP</b></a><br><br>파일 이름이 깨지지 않고 광고가 없는 압축 프로그램입니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-zip/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-capture"><img src="src/icons/capture.png" alt="" width="72"><br><b>모두의 캡쳐</b></a><br><br>긴 화면을 캡처하고 편집한 뒤 여러 장을 한곳에 모읍니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-capture/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-capture/releases?q=Mac&expanded=true"><img src="assets/btn-mac.svg" alt="Mac 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
</tr>
</table>

<div align="center"><sub>코드 서명이 없어 처음 설치할 때 Windows SmartScreen 경고가 뜰 수 있습니다. Mac은 처음 열 때 시스템 설정에서 "그래도 열기"가 필요할 수 있습니다.</sub></div>

## 모두의 PDF

**복잡한 문서 작업을 한곳에서**

PDF를 합치고 필요한 쪽을 정리하고 서명까지 할 수 있습니다.

![PDF 페이지 정리 화면 예시](src/visuals/pdf.png)

- 페이지 합치기, 나누기, 순서 변경
- 개인정보 가리기와 서명·도장
- 글자 인식 OCR · Office 변환은 Windows에서 지원
- 일부 기능은 운영체제에 따라 다릅니다.

## 모두의 ZIP

**압축을 열 때도 한글 이름 그대로**

광고 없이 압축파일을 열고 필요한 파일만 골라 정리합니다.

![한글 파일명 설명 이미지](src/visuals/zip.svg)

- 파일명 인코딩 자동 판별과 맥의 자모 합치기
- ZIP·7z 압축, ALZ·EGG·RAR 등 풀기
- 탐색기 우클릭으로 압축하고 풀기
- 기존 파일은 덮어쓰지 않음

## 모두의 캡쳐

**찍고, 표시하고, 필요한 화면을 한 장으로**

캡처한 뒤 화살표와 글자를 더하고, 여러 이미지를 한 캔버스에 배치합니다.

![여러 캡처를 배치하는 기능 설명 이미지](src/visuals/capture.svg)

- 긴 화면 스크롤 캡처
- 화살표·글자·형광펜 편집과 자유 캔버스
- 화면에 고정하고 글자·QR 읽기
- 개인정보 자동 가림: 빠뜨릴 수 있으므로 공유 전에 직접 확인해 주세요.

***

## 페이지 관리

- 앱 목록: `src/apps.json`, 아이콘 `src/icons/`, 소개 이미지 `src/visuals/`
- 빌드와 배포: `tools/update.sh` (바뀐 것이 있을 때만 커밋·push)
- 게시 대상: `docs/` (GitHub Pages)

코드는 MIT. 내장 글꼴은 Pretendard 부분 집합(SIL OFL, `src/Pretendard-LICENSE.txt`)이다.

아이콘 글자는 Jua(탭), Nanum Pen Script(큰 아이콘) 글꼴(SIL OFL)의 윤곽선이다. 원본은 `src/favicon/`.
