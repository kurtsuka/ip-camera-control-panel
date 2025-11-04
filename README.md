# IP 카메라 통합 제어 패널

IP 카메라를 원격으로 제어하고 스트레스 테스트를 수행할 수 있는 올인원 웹 기반 도구입니다.

## 🎥 주요 기능

### 1. 대상 IP 카메라 관리
- 여러 대의 IP 카메라 동시 제어
- ID/PW 전체 적용 기능
- IP 자동 채우기 (마지막 숫자 자동 증가)
- 설정 저장/불러오기 (localStorage)

### 2. ⚡ 기능 제어 (빠른 명령)
- **PTZ 제어**: Zoom In/Out, Preset 관리 (1-500)
- **이미지 설정**: TDN (Day/Night), IR Control, Denoise
- **고급 기능**: HDR, WDR, Image Flip (가로/세로)
- **OSD 설정**: Hailo OSD, CV OSD, Time OSD
- **시스템 관리**: Telnet, Reboot, Factory Reset, 로그 삭제

### 3. 🔁 API 명령 시퀀스 자동화 (스트레스 테스트)
- 사용자 정의 API 시퀀스 반복 실행
- 드래그 앤 드롭으로 순서 변경
- 각 API 명령마다 개별 휴지시간 설정
- 무한 반복 지원 (사이클 0)
- 실시간 통계: 총 요청, 성공/실패, 경과 시간
- 타임스탬프 및 로그 기록

### 4. 📜 통합 로그 시스템
- 실시간 색상 구분 (성공/실패/경고/정보)
- CSV 다운로드 지원
- 타임스탬프 기록

## 🚀 사용 방법

1. 웹 브라우저에서 `camera_unified_control.html` 파일을 엽니다.
2. 대상 IP 카메라 정보를 입력합니다 (IP, ID, PW).
3. 원하는 기능을 선택하거나 API 시퀀스를 설정합니다.
4. 실행 버튼을 클릭합니다.

## ⚠️ 주의사항

- **CORS 정책**: 브라우저의 CORS 정책으로 인해 로컬에서 실행 시 요청이 차단될 수 있습니다.
  - Chrome CORS 확장 프로그램 사용 권장
  - 또는 `--disable-web-security` 플래그로 Chrome 실행

## 📋 시스템 요구사항

- 최신 버전의 Chrome, Edge, Firefox 등 모던 브라우저
- JavaScript 활성화 필수
- 인터넷 연결 (카메라 API 호출용)

## 🛠️ 기술 스택

- Pure HTML5, CSS3, JavaScript (ES6+)
- 외부 종속성 없음 (단일 파일)
- LocalStorage API
- Drag and Drop API
- Fetch API with timeout

## 📝 버전 정보

**v3.0.0** (2025-11-04)
- 통합 제어 패널 출시
- 드래그 앤 드롭 UI 개선
- 아코디언 섹션 추가
- 버튼 스타일 통일 (폰트 10px)

## 📄 라이선스

MIT License

## 👤 작성자

Created with Claude Code
