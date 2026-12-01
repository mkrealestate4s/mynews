# tools/daily · 데일리 리포트 헬퍼 (2026-10-11 스크래치패드에서 옮김)

세션마다 스크래치패드가 비어서 잃어버리던 스크립트를 저장소에 보관한다. 쓰는 법은 `ops/HANDOVER.md` 5·6절.

- `gen_example_92.py` : 어제 포스트를 복제해 새 포스트를 만드는 생성기 예시(#92). 블록·검산 assert 를 바꿔 쓴다.
- `site_example_92.py` : index·sitemap·feed·title.txt·titles-archive·manifest·queue 등록 예시.
- `make_cards_example_wk1011.py` : 카드 스크립트 예시(공용 헤더 top/foot/hb/tlrows/checks + 블로그·인스타 문안).
- `grab_body.js` : 복사 버튼 텍스트를 받아 `publish/<slug>.txt` 발행본을 쓴다.
- `verify_mobile.js` : 390px 가로 오버플로·이미지·인스타 섹션 검증 (localhost:8899).

경로가 `/home/user/mynews` 와 옛 스크래치패드로 박혀 있으니 새 환경에 맞게 바꾼다.
- `gen_example_98.py` · `site_example_98.py` · `make_cards_example_mkd1019.py` : 2026-10-19 #98 최신 예시(경로 /home/claude/mynews, 6열 대시보드·가로막대 hb 카드).
- `gen_example_99.py` · `site_example_99.py` · `make_cards_example_hng1020.py` : 2026-10-20 #99 최신 예시(경로 /home/user/mynews, 청약 결과 글: 가로막대·statrow 교대).
- `gen_example_100.py` · `site_example_100.py` · `make_cards_example_gdk1021.py` : 2026-10-21 #100 최신 예시(경로 /home/user/mynews, 공공분양 본청약 글: 공급·분양가 가로막대 + 일정·임대료 statrow).
- `gen_example_101.py` · `site_example_101.py` · `make_cards_example_shd1022.py` : 2026-10-22 #101 최신 예시(경로 /home/user/mynews, 공공임대 발표 D-1 글: 일정 statrow + 날 수 가로막대 + 자격 statrow + 물량 가로막대).
- `gen_example_102.py` · `site_example_102.py` · `make_cards_example_gya1023.py` : 2026-10-23 #102 최신 예시(경로 /home/user/mynews, 공공분양 접수 D-3 글: 물량 세로 컬럼 + 일정 statrow + 물량·분양가 가로막대 + 조건 statrow).
- `gen_example_103.py` · `site_example_103.py` · `make_cards_example_dhb1024.py` : 2026-10-24 #103 최신 예시(경로 /home/user/mynews, 대표 단지 공고 전 글: 물량 세로 컬럼 + 일정 statrow + 평형 가로막대(railval) + 가정 분양가 가로막대 + 미확정 statrow).
- `gen_example_104.py` · `site_example_104.py` · `make_cards_example_akm1025.py` : 2026-10-25 #104 최신 예시(경로 /home/user/mynews, 민영 청약 D-1 글: 이번 주 물량 세로 컬럼 + 일정 statrow + 주간 단지 가로막대 + 분양가·계약금 가정 가로막대 + 확인 statrow).
- `gen_example_105.py` · `site_example_105.py` · `make_cards_example_trv1026.py` : 2026-10-26 #105 최신 예시(경로 /home/user/mynews, 민영 청약 D-day 글: 물량 세로 컬럼 + 일정 타임라인 + 주간·단지 가로막대 + 타입별 분양가 가로막대 + 확인 statrow).
- `gen_example_106.py` · `site_example_106.py` · `make_cards_example_gyd1027.py` : 2026-10-27 #106 최신 예시(경로 /home/user/mynews, 공공분양 접수 마감일 글: #102 수치 재사용 + 마감·다음 일정 statrow 2개 + 물량·분양가 가로막대).
- `gen_example_107.py` · `site_example_107.py` · `make_cards_example_akm1028.py` : 2026-10-28 #107 최신 예시(경로 /home/user/mynews, 민영 청약 결과 후속 D-day 글: 특공 모집·접수 세로 컬럼 + 가로막대 + 일정 statrow + 분양가 가로막대 + 확인 statrow).
- `gen_example_108.py` · `site_example_108.py` · `make_cards_example_shh1029.py` : 2026-10-29 #108 최신 예시(경로 /home/user/mynews, 공공임대 당첨 발표 D-1 글: 모집 구성 세로 컬럼 + 구성 가로막대(railval) + 일정 statrow + 면적별 임대료 가로막대 + 확인 statrow).
- `gen_example_109.py` · `site_example_109.py` · `make_cards_example_arw1030.py` : 2026-10-30 #109 최신 예시(경로 /home/user/mynews, 민영 분상제 단지 견본주택 개관일 글: 공급 구성 세로 컬럼 + 특공·일반 가로막대 + 일정 statrow + 분양가 범위 가로막대 + 계약금·지역 statrow).
- `gen_example_110.py` · `site_example_110.py` · `make_cards_example_gdk1031.py` : 2026-10-31 #110 최신 예시(경로 /home/user/mynews, #100 수치 재사용 후속 D-2 글: 특공·일반 세로 컬럼 + 공급 가로막대 + 일정 statrow + 분양가 가로막대 + 임대료 statrow).
- `gen_example_111.py` · `site_example_111.py` · `make_cards_example_nl1031.py` : 2026-10-31 #111 오후 특집(정책 발표 글: 지구별 세로 컬럼 + 가로막대 6줄 + 누적 statrow + 기간 가로막대 + 토허 statrow). 청약 일정 꼴이 아닌 예시.
- `gen_example_112.py` · `site_example_112.py` · `make_cards_example_mk9.py` : 2026-11-01 #112 (대표 단지 재건축 입찰 현설 D-1 글: 단지별 계획 세대 세로 컬럼 + 일정 statrow + 3.3㎡당 공사비 가로막대 + 입찰조건 statrow). 전날 오후 특집은 pending 으로 내리는 예시.
- `gen_example_113.py` · `site_example_113.py` · `make_cards_example_gcv1102.py` : 2026-11-02 #113 (민영 분상제 단지 특공 접수일 글: 블록별 세로 컬럼 + 특공·일반 가로막대 + 일정 statrow + 분양가 가로막대 + 자격 statrow).
- `gen_example_114.py` · `site_example_114.py` · `make_cards_example_nov1103.py` : 2026-11-03 #114 (주간 견본주택 묶음 글: 단지별 규모 세로 컬럼 + 가로막대 + 일정 statrow + 이번 주 접수 statrow + 일반분양 비율 가로막대).
- `gen_example_115.py` · `site_example_115.py` · `make_cards_example_gw1104.py` : 2026-11-04 #115 (재건축 단독 응찰 글: 3.3㎡당 공사비 세로 컬럼(대시보드) + 진행 statrow + 두 단지 세대 가로막대 + 수의계약 흐름 statrow). 청약 꼴이 2편 이어진 다음 날의 예시.
- `gen_example_116.py` · `site_example_116.py` · `make_cards_example_sl1105.py` : 2026-11-05 #116 (서울 아파트 매물 집계 글: 매물 추이 세로 컬럼(대시보드) + 일정형 타임라인 + 구별 증가 statrow + 증가율 가로막대 + 매물·거래 statrow). 청약·재건축 꼴이 이어진 뒤 다른 꼴로 간 예시.
- `gen_example_117.py` · `site_example_117.py` · `make_cards_example_rc1106.py` : 2026-11-06 #117 (제도 발표 글: 개포 가구 세로 컬럼(대시보드) + 두 창구 statrow + 인가 기간 가로막대 + 시점 statrow). 청약·재건축·매물 꼴 뒤 제도 꼴 예시.
- `gen_example_118.py` · `site_example_118.py` · `make_cards_example_gk1107.py` : 2026-11-07 #118 (공공분양 신상품 특공 D-2 글: 공급 구성 세로 컬럼(대시보드) + 구조 statrow + 일정 statrow + 공급가·첫 지분 가로막대 + 특공 배분 imgslot).
- `gen_example_119.py` · `site_example_119.py` · `make_cards_example_mk13.py` : 2026-11-08 #119 (대표 단지 시공사 확정 글: 계획 가구 세로 컬럼(대시보드) + 투표 가로막대 + 선정 흐름 statrow + 3.3㎡당 공사비 가로막대 + 목동 현황 statrow).
- `gen_example_120.py` · `site_example_120.py` · `make_cards_example_ysr1109.py` : 2026-11-09 #120 (청년안심주택 주의형 글: 주간 일정 세로 컬럼(대시보드) + 구성 가로막대(railval) + 일정 statrow + 보증금·월세 축 분리 가로막대 + 주간 시장 statrow).
- `gen_example_121.py` · `site_example_121.py` · `make_cards_example_fjj1110.py` : 2026-11-10 #121 (민영 1순위 D-day 글: 특공 6유형 세로 컬럼(대시보드) + 공급 가로막대 + 일정 statrow + 타입별 최저 분양가 가로막대 + 계약금 statrow).
- `gen_example_122.py` · `site_example_122.py` · `make_cards_example_emj1111.py` : 2026-11-11 #122 (대표 단지 재초환 예정액 글: 부과율 구간 세로 컬럼(대시보드) + 단지별 1인당 가로막대(railval) + 절차 statrow + 구간 가로막대 + 감면 statrow).
- `gen_example_123.py` · `site_example_123.py` · `make_cards_example_far1112.py` : 2026-11-12 #123 (제도 방안 글: 용도지역별 1.2배 세로 컬럼(대시보드) + 지금/1.2배 가로막대 + 조건 statrow + 1.2배·1.3배 가로막대 + 흐름 statrow).
- `gen_example_124.py` · `site_example_124.py` · `make_cards_example_mk4.py` : 2026-11-13 #124 (대표 단지 입찰 마감 D-3 글: 지금/계획 가구 세로 컬럼(대시보드) + 일정 statrow + 3.3㎡당 공사비 가로막대 + 입찰 전 상황 statrow + 찬성률 가로막대).
- `gen_example_125.py` · `site_example_125.py` · `make_cards_example_th10.py` : 2026-11-14 #125 (제도 집계 글: 월별 신청 5열 세로 컬럼(대시보드) + 일정 statrow + 권역별 증가율 가로막대 + 신청가격 statrow + 비중 가로막대).
- `gen_example_126.py` · `site_example_126.py` · `make_cards_example_ghe1115.py` : 2026-11-15 #126 (서울 민영 분양 공고 글, 분상제 미적용 주의형: 타입별 최고가 세로 컬럼(대시보드) + 공급 가로막대 + 안내 일정 statrow + 84㎡ 가로막대 + 개요 statrow).
- `gen_example_127.py` · `site_example_127.py` · `make_cards_example_jhr1116.py` : 2026-11-16 #127 (서울 민영 1순위 D-1 글: 타입별 일반분양 5열 세로 컬럼(대시보드) + 공급 가로막대 + 일정 statrow + 분양가 가로막대 + 개요 statrow).
- `gen_example_128.py` · `site_example_128.py` · `make_cards_example_mkr1117.py` : 2026-11-17 #128 (화 재건축 해설형, 입찰 유찰 결과 글: 현설/입찰 3열 세로 컬럼(대시보드) + 현설·입찰 가로막대 + 남은 단계 statrow + 공사비 가로막대 + 목동 선정 statrow). 3줄 요약 `<p><strong>3줄 요약</strong><br>…`, 본문 2,926자.
- `gen_example_129.py` · `site_example_129.py` · `make_cards_example_rmd1118.py` : 2026-11-18 #129 (수 제도 Q&A형, 리모델링 동의율 75→70%: 동의율 3열 세로 컬럼(대시보드) + 750/700 가로막대 + 시행 시점 statrow + 규모별 가로막대(railval) + 같이 바뀐 3가지 statrow + 그림 없는 Q5). 본문 2,865자. 생성기 꼬리는 #127 의 공용 블록을 인라인으로 넣었다(g_tail.py 는 저장소에 없다).
- `gen_example_130.py` · `site_example_130.py` · `make_cards_example_dbw1119.py` : 2026-11-19 #130 (목 청약 단지 비교형, 디에이치 반포124 추정 분양가 vs 원베일리 실거래: 3.3㎡당 3열 세로 컬럼(대시보드) + 84㎡ 4줄 가로막대 + 일정 statrow + 평형 가로막대(railval) + 자금 statrow). 본문 2,810자. 07:20 1차 푸시 후 본문 보강해 재푸시.
- `gen_example_131.py` · `site_example_131.py` · `make_cards_example_hah1120.py` : 2026-11-20 #131 (금 주의형 대신 재건축 해설형, 하안주공5단지 시공사 한화: 공사비 3열 세로 컬럼(대시보드, imgslot 3번) + 규모 statrow + 수주 비중 가로막대 + 남은 단계 statrow). 본문 2,951자. 생성기는 #130 꼬리를 그대로 붙였다.
- `gen_example_132.py` · `site_example_132.py` · `make_cards_example_ssu1121.py` : 2026-11-21 #132 (토 구 단위 일정형, 성수2지구 시공사 총회 당일 · 성수 1~4지구 달력: 공사비 3열 세로 컬럼(대시보드, imgslot 5번) + 달력 statrow 4줄 + 2지구 statrow + 가구 가로막대). 본문 2,920자.
- `gen_example_133.py` · `site_example_133.py` · `make_cards_example_jrp1121.py` : 2026-11-21 #133 (오후 추가 발행 x1, 대표 키워드 요청. 청약 무순위 Q&A형: 공급가 3열 세로 컬럼(대시보드) + 일정 statrow + 자격 statrow + 그림 없는 Q3 + 공급가 vs 거래가 가로막대 + 계약금 statrow). 본문 3,137자. job_id 는 `<slug>-x1`.
- `gen_example_134.py` · `site_example_134.py` · `make_cards_example_dth1122.py` : 2026-11-22 #134 (일 실거래 비교형, 동탄 신고가 44.5% vs 한강벨트 10월 거래 −73.1%: 작년/올해 4열 세로 컬럼(대시보드) + 감소율 가로막대 + 신고가 statrow + 단지 사례 가로막대 + 대출 한도 statrow). 본문 2,819자. 생성기 꼬리는 #132 것을 그대로 썼다.
- `gen_example_135.py` · `site_example_135.py` · `make_cards_example_nw41123.py` : 2026-11-23 #135 (월 일정형 묶음, 11월 넷째 주 서울 4곳: 주간 물량 4열 세로 컬럼(대시보드, imgslot 5번) + 날짜 달력 statrow 5줄 + 줍줍 공급가 statrow + 84㎡ 분양가 가로막대 + 그림 없는 단지 섹션 2개). 본문 2,898자.
- `gen_example_136.py` · `site_example_136.py` · `make_cards_example_mk12.py` : 2026-11-24 #136 (화 재건축 해설형, 목동12단지 GS건설 선정: 계획 가구 4열 세로 컬럼(대시보드) + 지금/계획 가로막대 + 선정 흐름 statrow + 3.3㎡당 공사비 가로막대 + 목동 현황 statrow). 생성기는 #135 꼬리를 그대로 썼다.
- `gen_example_137.py` · `site_example_137.py` · `make_cards_example_jbs1125.py` : 2026-11-25 #137 (수 제도 Q&A형, 종부세 비거주 1주택 공제: 공정시장가액비율 3열 세로 컬럼(대시보드) + 공제 3줄 가로막대 + 일정 statrow + 공시가 16억 과세표준 가로막대 + 같이 바뀌는 것 statrow + 그림 없는 Q5). 본문 2,844자. 생성기는 #136 꼬리를 그대로 썼다.
- `gen_example_138.py` · `site_example_138.py` · `make_cards_example_vbl1125.py` : 2026-11-25 #138 오후 특집(사용자 지시, 추가 발행 x1). 위반건축물 양성화 12/17 시행 실행 가이드: 규모 4열 세로 컬럼(대시보드, imgslot 2번) + 일정 statrow + 대상 statrow(연면적·세대당 기준이 달라 막대 대신) + 절차 statrow + 체크. 본문 2,812자. job_id `<slug>-x1`, 아침 #137 은 posted.
- `gen_example_139.py` · `site_example_139.py` · `make_cards_example_jrr1126.py` : 2026-11-26 #139 (목 청약 비교형, 잠실 래미안아이파크 줍줍 경쟁률: 유형별 신청자 3열 세로 컬럼(대시보드) + 신청자 가로막대 + 공급가 vs 실거래 가로막대 + 2024 경쟁률 statrow + 일정 statrow). 본문 2,815자. #133 후속(새 숫자=경쟁률), 전날 x1 #138 은 posted.
- `gen_example_140.py` · `site_example_140.py` · `make_cards_example_h671127.py` : 2026-11-27 #140 (금 주의형 대신 재건축 해설형, 하안주공6·7단지 IPARK현산: 공사비 4열 세로 컬럼(대시보드) + 규모 statrow + 지금/계획 가구 가로막대 + 총회 찬성 가로막대 + 남은 단계 statrow). 본문 2,843자. 생성기는 #131 블록을 #139 에 얹었다.
- `gen_example_141.py` · `site_example_141.py` · `make_cards_example_spsb1128.py` : 2026-11-28 #141 (토 구 단위 일정형, 송파 −0.50% vs 성북 +0.33%: 전세 3열 세로 컬럼(대시보드, imgslot 5번) + 12월 날짜 statrow + 송파 3주 가로막대 + 성북 statrow + 체크). 본문 2,827자.
- `gen_example_142.py` · `site_example_142.py` · `make_cards_example_rdp1129.py` : 2026-11-29 #142 (일 전월세 비교형, 래미안대치팰리스 전세 18.5→22.5억 vs 잠실 엘스 매매 37→31억: 84㎡ 전세 3열 세로 컬럼(대시보드) + 래대팰 가로막대 + 도곡렉슬 statrow + 엘스 가로막대 + 전세가율 statrow + 그림 없는 날짜 섹션). 본문 2,950자.
- `gen_example_143.py` · `site_example_143.py` · `make_cards_example_dw11130.py` : 2026-11-30 #143 (월 일정형 묶음, 12월 첫째 주 청약 · 왕숙 한신더휴 센텀 특공 당일: 전주/이번 주/단지 4열 세로 컬럼(대시보드) + 날짜 달력 statrow 5줄 + 타입별 가로막대 + 단지 물량 가로막대 + 서초 아트팰리스 statrow). 본문 2,890자.
- `gen_example_144.py` · `site_example_144.py` · `make_cards_example_as41201.py` : 2026-12-01 #144 (화 재건축 해설형, 안산 주공4단지 호반건설: 공사비 4열 세로 컬럼(대시보드) + 규모 statrow + 가구당 공사비 가로막대 + 안산 두 곳 가로막대 + 남은 단계 statrow). 본문 2,878자. 생성기 꼬리는 #140 것을 g_tail 로 잘라 붙였다.
- `gen_example_145.py` · `site_example_145.py` · `make_cards_example_jb26.py` : 2026-12-01 #145 (저녁 추가 발행 x1, 공장 블로그 요청 #7. 2026 종부세 고지 작년 대비 Q&A형: 1인당 평균 4열 세로 컬럼(대시보드) + 고지 인원 가로막대(railval) + 증가율 가로막대 + 서울 statrow + 2027 과세표준 가로막대 + 그림 없는 분납 Q5). 본문 3,452자. job_id `<slug>-x1`, 아침 #144 는 posted.
- `gen_example_146.py` · `site_example_146.py` · `make_cards_example_jsl1202.py` : 2026-12-02 #146 (수 Q&A형 대출 제도 글: 보증비율 세로 컬럼(대시보드) + 조건 statrow + 보증비율 가로막대 + 일정·규모 statrow + 4억 예시 가로막대).
