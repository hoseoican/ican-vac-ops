# I CAN 해요 운영센터 (2027 초등학교 방과후 프로그램 공급사업 · 방학집중형)

호서대학교 AI·SW교육센터 운영진 전용 화면입니다. 주소: https://hoseoican.github.io/ican-vac-ops/
소외지역형 운영센터(https://hoseoican.github.io/ican-ops/)를 복제해 만들었습니다.

- 화면: `index.html` 한 파일. 데이터는 파일 안에 없고, 운영진이 로그인하면 구글 시트에 연결된 Apps Script 서버에서 불러옵니다.
- 서버 주소: `config.js`의 `ICAN_API`(…/exec). 비어 있으면 예시 자료로 도는 미리보기입니다.
- 서버는 소외지역형과 따로 둡니다(방학집중형 전용 구글 시트 + Apps Script).
- 브라우저 저장 이름은 `ivac-`로 시작합니다. 같은 주소(hoseoican.github.io)의 소외지역형 운영센터와 섞이지 않게 하기 위해서입니다.
- 사업 정보는 `config.js`의 `ICAN_BIZ`(key vac = 운영 관리의 방학집중형)로 정합니다. 강사 · 배치는 운영 관리(hoseo_ops)에서 받아 「강사 현황」에 넣습니다.
- 사업 현황 센터(https://hoseoican.github.io/ican-center/)에는 방학집중형을 한 사업으로 등록해 함께 봅니다.
- 새 사업 만들기: `tools/new_biz.py`(소외지역형 운영센터 index.html → 새 사업용), 색은 `tools/recolor.py`.
- `Code.gs`(서버 코드)는 이 저장소에 올리지 않습니다.

고치는 법: 화면을 바꾸면 `index.html`만 다시 올립니다(1~2분 뒤 반영). 서버 코드를 바꿀 때만 Apps Script에 붙여 넣고 「배포 관리 → 새 버전」으로 배포합니다.
