<div align="center">

# 모두의 앱

Windows·macOS·Android 무료 오픈소스 앱

<a href="https://modu.life-debugging.com"><img src="assets/btn-site.svg" alt="다운로드 사이트" height="36"></a>

</div>

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-pdf"><img src="src/icons/pdf.png" alt="" width="72"><br><b>모두의 PDF</b></a><br><br>PDF 보기, 합치기, 나누기, 개인정보 가리기를 내 PC 안에서 합니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases?q=Mac&expanded=true"><img src="assets/btn-mac.svg" alt="Mac 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-pdf/releases?q=Android&expanded=true"><img src="assets/btn-apk.svg" alt="Android 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-zip"><img src="src/icons/zip.png" alt="" width="72"><br><b>모두의 ZIP</b></a><br><br>파일 이름이 깨지지 않고 광고가 없는 압축 프로그램입니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-zip/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/debugginglife365/personal-modu-capture"><img src="src/icons/capture.png" alt="" width="72"><br><b>모두의 캡쳐</b></a><br><br>화면을 캡처하고 한국어 개인정보를 기기 안에서 가려 줍니다. 자동 가림은 빠뜨릴 수 있어 확인이 필요합니다.<br><br><a href="https://github.com/debugginglife365/personal-modu-capture/releases/latest"><img src="assets/btn-win.svg" alt="Windows 다운로드" height="36"></a><br><a href="https://github.com/debugginglife365/personal-modu-capture/releases?q=Mac&expanded=true"><img src="assets/btn-mac.svg" alt="Mac 다운로드" height="36"></a><br><br><sub>&nbsp;</sub></td>
</tr>
</table>

<div align="center"><sub>코드 서명이 없어 처음 설치할 때 Windows SmartScreen 경고가 뜰 수 있습니다. Mac은 처음 열 때 시스템 설정에서 "그래도 열기"가 필요할 수 있습니다.</sub></div>

## 왜 모두의 앱인가

### 모두의 PDF

**문서를 외부 서버에 올리지 않고 내 PC에서 처리합니다.**

- 가린 쪽은 글자 정보를 없애고, 저장한 뒤 다시 검사
- 합치기·나누기·서명·OCR·Office 변환(Windows)
- 무료 오픈소스 (MIT)

### 모두의 ZIP

**한글 파일 이름이 깨지지 않고 광고가 없습니다.**

- 파일명 인코딩 자동 판별, 맥의 자모 분리 합치기
- ALZ·EGG·RAR 풀기
- 기존 파일은 덮어쓰지 않음

### 모두의 캡쳐

**캡처한 화면의 개인정보를 내 기기 안에서 가립니다.**

- 전화·주민번호·계좌·카드 자동 가림 (빠뜨릴 수 있어 확인 필요)
- 긴 화면 스크롤 캡처
- 캡처한 그림은 밖으로 보내지 않음

***

## 페이지 관리

- 앱 목록: `src/apps.json`, 아이콘 `src/icons/`
- 빌드와 배포: `tools/update.sh` (바뀐 것이 있을 때만 커밋·push)
- 게시 대상: `docs/` (GitHub Pages)

코드는 MIT. 내장 글꼴은 Pretendard 부분 집합(SIL OFL, `src/Pretendard-LICENSE.txt`)이다.

아이콘 글자는 Jua(탭), Nanum Pen Script(큰 아이콘) 글꼴(SIL OFL)의 윤곽선이다. 원본은 `src/favicon/`.
