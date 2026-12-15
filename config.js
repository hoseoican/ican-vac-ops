/* 운영센터 설정 (방학집중형)
   ICAN_BIZ    : 사업 정보. key = 운영 관리(hoseo_ops)의 사업 구분(vac 방학집중형 · rural 소외지역형), short = 화면에 크게 쓰는 이름,
                 season = 운영 관리에서 읽을 시기 이름(비우면 가장 최근 시기), terms = 프로그램 운영 시기 이름(1 · 2번), instPay:false = 강사비를 사업비로 주지 않음(강사비 지급 메뉴 · 학급당 강사비 줄 뺌)
   ICAN_API    : 이 사업 구글 시트의 Apps Script 웹 앱 주소(…/exec). 비어 있으면 '미리보기'(예시 자료, 이 컴퓨터에만 저장)로 동작합니다.
   ICAN_HUB_API: 사업 현황 센터 웹 앱 주소(예산 화면 「현황 센터로 보내기」가 여기로 보냄)
   ICAN_CENTER : 왼쪽 아래 「운영 관리」 단추 주소(강사 배치 · 서류 · 학교)
   사업 색은 tools/recolor.py 로 바꿉니다(방학집중형 #1f6fb2 = 운영 관리의 사업 색). */
window.ICAN_BIZ = { key:'vac', name:'초등방과후(방학집중형)', short:'방학집중형', season:'', terms:['겨울방학','여름방학'], instPay:false };
window.ICAN_API = 'https://script.google.com/macros/s/AKfycbzdAsKg-yQbgKsFishdSr_wbKXXFT6oEXkK71_BuIt_x6urs2T2OW8zFzMOLkIyOAcL/exec';
window.ICAN_CENTER = 'https://hoseoican.github.io/hoseo_ops/app.html?admin';
window.ICAN_HUB_API = 'https://script.google.com/macros/s/AKfycbx8JKt9tVXUyAtNeT8haptvMV6iM5eKfYoWlVtywtpAGZQDAIqbUHEzfMJ1LRCKHPsl/exec';
