# -*- coding: utf-8 -*-
"""리포트 #152 (2026-12-07 월 · 일정형 묶음) 12월 둘째 주 청약 일정. #151 포스트에 얹었다.

메인 검색어: 12월 둘째 주 청약 일정
글 종류: 월요일 일정형(여러 단지 한 편).
핫이슈 훑기: 디에이치 반포124 분양가 3.3㎡당 9,768만원 확정(12/4, 이투데이·서울경제·네이트 중계 다수) → 오늘 묶음 글 한 섹션.
  특공 접수 보도 28일 → 단독 글은 공고(17일) 확인 뒤 D-1 검토.

수치와 검산
  사건일과 오늘의 간격: 리얼투데이 집계 12/5 → 2일 · 이번 주 접수 12/7~11 → 0일 · 반포124 분양가 확정 12/4 → 3일.
  리얼투데이: 전국 12곳 9,666가구(오피스텔·공공분양·청년안심주택 포함, 행복주택 제외)
  대단지 3곳 5,324 = 세종 2,191 + 일광 THE S 1,968 + 경북도청 푸르지오 퍼스티온 1,165 ✓
  세종스마트시티 엘 수자인(BS한양) 아파트 2,191 + 오피스텔 125실 · 8일 1순위 · 분상제 · 전국 기타지역
     L6 84㎡ 단일, 84A 약 6억8,060만(청약 정보 사이트 정리) · 잔금 30% 2억418만 → 6억8,060×0.3 = 2억418 ✓ · 계약금 10% 6,806만
  용인반도체클러스터 동일하이빌 파크밸리 2단지 661가구 · 9일 1순위 · 공공택지 민영 분상제
  호반써밋 에디션 위례(하남 학암동) 최고 48층 576실 = 121A 284 + 121B 284 + 186 PH 8 ✓ · 8일 청약 · 11일 발표 · 12일 계약 · 만 19세 이상, 주택 소유 무관, 추첨
  발표 12/15 같은 곳 6곳: 일광 THE S · 경북도청 푸르지오 · 세종 L6 · L7 · 송도 대광로제비앙 · 사천 S4 (청약 정보 사이트 정리)
  반포124: 3.3㎡당 9,768만(12/4 서초구 분양가심사위) vs 래미안 트리니원 8,484만 → 차 1,284만 · 15.1% · 84㎡ 약 33억2,000만(예상 보도)
     일반분양 1,801 = 특공 930 + 일반 871 ✓ · 84㎡ 비중 75.4% · 공고 17일, 특공 28일(보도, 구청 협의)
     25억 초과 주택 주담대 2억 → 84㎡ 33억2,000만 − 2억 = 31억2,000만
  청량리 롯데캐슬 하이루체 줍줍 1가구 4만4,669명(12/2)
  대시보드 세로 (2,191 → 86%): 1,968 → 77.2 · 1,165 → 45.7 · 661 → 25.9
  카드3 가로 (2,191 → 100): 89.8 · 53.2 · 30.2
  카드5 가로 (9,768 → 100): 8,484 → 86.9

단정하지 않은 것
  · 단지별 접수일은 자료마다 하루씩 다르다(특공/1순위) → 청약홈 확인
  · 세종 분양가·발표일 겹침 목록: 정보 사이트 정리 기준
  · 반포124 1순위 날짜·발표일·타입별 분양가: 17일 공고 전 미확정
  · 위례 576실 상품 종류: '실' 단위 공급이라는 것만 씀
  · 보편형 공공임대 전환: 12월 시행령 개정 추진 단계, 매입 대상·시점 미정
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-06-apgujeong-185.html"
SLUG, PRE = "2026-12-07-cheongyak-dec-wk2", "dw21207"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 152, "2026-12-07"
PREV_SLUG = "apgujeong-185"
BANNED = ["압구정", "185억", "현대7차"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "12월 둘째 주 청약 일정, 발표일 겹치면 무효"
DESC = ("12월 둘째 주 청약 일정은 전국 12곳 9,666가구입니다. 8일 세종스마트시티 엘 수자인 1순위, 9일 용인 동일하이빌 파크밸리, "
        "11일 브릭스 방배 접수가 이어지고 15일에는 6곳 발표가 겹칩니다. 분양가 9,768만원으로 확정된 디에이치 반포124 공고 일정도 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="이번 주 전국 12곳 9,666가구 청약. 대단지 3곳 5,324가구, 15일 발표 6곳 겹침, 반포124는 3.3㎡당 9,768만원 확정·17일 공고 예정.">
<meta property="og:type" content="article">
<meta property="og:image" content="{OG}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{URL}">
<link rel="canonical" href="{URL}">
<link rel="alternate" type="application/rss+xml" title="부동산 인사이트 RSS" href="../feed.xml">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"NewsArticle",
 "headline":"{TITLE}",
 "description":"{DESC}",
 "image":"{OG}",
 "datePublished":"{DATE}","dateModified":"{DATE}",
 "author":{{"@type":"Organization","name":"부동산 인사이트"}},
 "publisher":{{"@type":"Organization","name":"부동산 인사이트"}},
 "mainEntityOfPage":"{URL}","inLanguage":"ko"}}
</script>'''

HEADER = f'''<header>
  <div class="eyebrow">2026 · 12월 부동산 키워드 리포트 #{NO}</div>
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">12월 둘째 주 청약,<br>12곳 9,666가구</h1>
  <p class="sub"><strong>12월 둘째 주 청약 일정</strong>은 세종·부산 기장·경북 대단지 세 곳이 물량의 절반을 넘깁니다. 15일에는 여섯 곳의 당첨자 발표가 겹칩니다. <span class="mark">발표일이 같은 단지에 두 곳 이상 넣으면 모두 무효가 될 수 있습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/7~11</div><div class="kw">9,666가구</div>
      <p>전국 <strong>12곳</strong> 청약 접수.</p></div>
    <div class="kcard"><div class="hot">대단지 3곳</div><div class="kw">5,324가구</div>
      <p>세종·기장·경북 <strong>절반 넘게</strong>.</p></div>
    <div class="kcard"><div class="hot">12/15 발표</div><div class="kw">6곳</div>
      <p>같은 날 발표, <strong>중복 주의</strong>.</p></div>
    <div class="kcard"><div class="hot">반포124</div><div class="kw">9,768만</div>
      <p>3.3㎡당, <strong>17일 공고</strong> 예정.</p></div>
  </div>

  <div class="colchart">
    <h3>이번 주 큰 단지 4곳 (가구)</h3>
    <span class="badge">상위 3곳이 5,324가구</span>
    <div class="cols">
      <div class="col"><div class="v" style="--h:86%">2,191</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:77.2%">1,968</div><div class="barv" style="--h:77.2%"></div></div>
      <div class="col dim"><div class="v" style="--h:45.7%">1,165</div><div class="barv" style="--h:45.7%"></div></div>
      <div class="col dim"><div class="v" style="--h:25.9%">661</div><div class="barv" style="--h:25.9%"></div></div>
    </div>
    <div class="collbl"><span>세종</span><span>일광</span><span>경북도청</span><span>용인</span></div>
    <p class="cap">리얼투데이 집계(2026년 12월 5일 보도) 기준입니다. 세종스마트시티 엘 수자인은 아파트 가구 수만 넣었고 오피스텔 125실은 뺐습니다. 막대 길이는 2,191가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 12월 둘째 주 청약 일정, 발표일 겹치면 무효"),
    ("02-dates", "12월 둘째 주 청약 일정, 날짜순"),
    ("03-big", "대단지 3곳이 5,324가구"),
    ("04-banpo", "디에이치 반포124, 17일 공고 예정"),
    ("05-record", "3.3㎡당 9,768만원, 역대 최고"),
    ("06-check", "12월 둘째 주 청약 넣기 전 3가지"),
]

imgs = "\n".join(
    f'    <img class="card-art" data-file="{PRE}-{n}.png" src="../images/cards/report/{PRE}-{n}.png"'
    f' alt="카드뉴스 {i}/6 · {d}" loading="lazy" width="1080" height="1080">'
    for i, (n, d) in enumerate(CARDNAMES, 1))
CARDS = f'''<section id="cards">
  <h2>카드뉴스로 한눈에</h2>
  <p class="cards-hint">옆으로 넘기며 핵심만. 이미지를 저장해 활용하셔도 좋습니다.</p>
  <div class="ilabel"><span class="s">현재 테마의 카드 6장</span><button class="allbtn" type="button" data-all="theme" data-fn="cards" data-count="6">⬇ 6장 전체 저장</button></div>
  <div class="cards">
{imgs}
  </div>
</section>'''

ARTICLE = '''<article data-tags="12월 둘째 주 청약 일정,청약일정,세종스마트시티 엘 수자인,일광 THE S,경북도청 푸르지오 퍼스티온,동일하이빌 파크밸리,호반써밋 에디션 위례,브릭스 방배,디에이치 반포124,분양가상한제">
  <h2>12월 둘째 주 청약 일정, 발표일 겹치면 무효</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 12월 둘째 주 청약 일정, 발표일 겹치면 무효"></span>

  <p><strong>3줄 요약</strong><br>12월 둘째 주(7~11일)에는 전국 12곳에서 9,666가구가 청약 접수를 받습니다.<br>세종스마트시티 엘 수자인, 일광 THE S, 경북도청 푸르지오 퍼스티온 세 곳이 5,324가구로 절반을 넘고, 15일에는 여섯 곳의 당첨자 발표가 겹칩니다.<br>분양가가 3.3㎡당 9,768만원으로 정해진 디에이치 반포124는 17일 입주자모집공고가 예정돼 있어 이번 주 접수는 없습니다.</p>

  <p>12월 둘째 주 청약 일정은 숫자로 보면 꽤 큰 주입니다. 부동산 리서치업체 리얼투데이가 5일 낸 집계로는 7일부터 11일까지 전국 12곳에서 9,666가구가 청약을 받습니다. 오피스텔과 공공분양, 청년안심주택 공공지원 민간임대까지 넣은 숫자이고 행복주택은 뺐습니다.</p>
  <p>물량은 지방 대단지에 몰려 있습니다. 세종 합강동, 부산 기장 일광, 경북도청 신도시에서 각각 1,000가구가 넘는 단지가 나옵니다. 서울에서는 방배동 청년안심주택 한 곳이 접수를 받고, 수도권에서는 하남 위례와 인천 송도·청라, 용인에서 일정이 잡혀 있습니다.</p>
  <p>이번 주에 특히 챙길 것은 날짜보다 발표일입니다. 15일 하루에 여섯 곳의 당첨자 발표가 몰려 있어서, 여러 곳에 넣어 보려는 사람은 어느 단지끼리 발표일이 같은지부터 확인해야 합니다. 아래에서 날짜순으로 정리했습니다.</p>

  <h3>12월 둘째 주 청약 일정, 날짜순으로 보면</h3>
  <div class="chart" data-img="카드뉴스 2번 · 12월 둘째 주 청약 일정, 날짜순">
    <h3>12월 둘째 주 청약 달력</h3>
    <h4>청라 아크원 푸르지오</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">7일</span>
      <span class="desc">인천 청라 접수.</span></div>
    <h4>세종 엘 수자인 1순위 · 위례 · 송도</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">8일</span>
      <span class="desc">이번 주 가장 붐비는 날.</span></div>
    <h4>용인 동일하이빌 파크밸리 2단지</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">9일</span>
      <span class="desc">1순위, 661가구.</span></div>
    <h4>총신대입구(이수)역 브릭스 방배</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">11일</span>
      <span class="desc">청년안심주택 접수.</span></div>
    <h4>당첨자 발표 6곳</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">15일</span>
      <span class="desc">발표일 같은 곳 중복 주의.</span></div>
    <p class="cap">리얼투데이 집계와 언론 보도(2026년 12월 4~5일), 청약 정보 사이트 정리 기준입니다. 특별공급과 1순위 날짜가 자료마다 하루씩 다르게 나오는 단지가 있으니 접수 전 청약홈에서 확인하십시오.</p>
  </div>
  <p>월요일인 7일은 인천 청라동 청라 아크원 푸르지오가 문을 엽니다. 본격적인 날은 8일입니다. 세종스마트시티 엘 수자인 1순위, 하남 학암동 호반써밋 에디션 위례, 인천 송도동 송도 대광로제비앙 모아엘가가 같은 날 접수를 받습니다.</p>
  <p>9일에는 용인반도체클러스터 동일하이빌 파크밸리 2단지가 1순위를 받습니다. 11일에는 서울 서초구 방배동의 청년안심주택 총신대입구(이수)역 브릭스 방배가 접수를 받습니다. 청년안심주택은 분양이 아니라 임대라서 청약통장 순위보다 나이·소득·자산 기준이 먼저 걸립니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 기사마다 "8일 청약"이라고 쓴 단지도 실제로는 7일 특별공급, 8일 1순위처럼 단계가 나뉘는 경우가 많습니다. 특공 대상인지, 해당 지역인지, 기타 지역인지에 따라 내가 넣는 날이 달라지니 공고문의 일정표를 한 번 더 보는 것이 안전합니다.</p>

  <h3>8일 1순위 세종스마트시티 엘 수자인, 대단지 3곳이 5,324가구</h3>
  <div class="chart" data-img="카드뉴스 3번 · 대단지 3곳이 5,324가구">
    <h3>이번 주 큰 단지 (가구)</h3>
    <div class="bar"><label>세종 엘 수자인</label>
      <div class="rail"><div class="fill" style="width:100%">2,191</div></div></div>
    <div class="bar"><label>일광 THE S</label>
      <div class="rail"><div class="fill gray" style="width:89.8%">1,968</div></div></div>
    <div class="bar"><label>경북도청 푸르지오</label>
      <div class="rail"><div class="fill gray" style="width:53.2%">1,165</div></div></div>
    <div class="bar"><label>용인 동일하이빌</label>
      <div class="rail"><div class="fill gray" style="width:30.2%">661</div></div></div>
    <p class="cap">리얼투데이 집계(2026년 12월 5일 보도) 기준입니다. 세종은 아파트만 넣었습니다. 막대 길이는 2,191가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>이번 주 물량의 중심은 세종입니다. BS한양이 공급하는 세종스마트시티 엘 수자인은 합강동 5-1생활권 여러 블록에 아파트 2,191가구와 오피스텔 125실로 들어섭니다. 분양가상한제가 적용되고, 세종은 전국 거주자도 기타지역으로 청약할 수 있어 지역 제한이 느슨한 편입니다.</p>
  <p>청약 정보 사이트에 정리된 L6블록 전용 84㎡A 분양가는 약 6억8,060만원입니다. 이 값이라면 계약금 10%는 약 6,806만원이고, 잔금 30%는 약 2억418만원입니다. 다만 블록마다 분양가가 다르고 공고문 기준 값은 아니니, 넣을 블록의 공고문에서 다시 보셔야 합니다.</p>
  <p>부산 기장군 일광 THE S는 1,968가구, 경북도청 신도시의 경북도청 푸르지오 퍼스티온은 1,165가구입니다. 세 단지를 합치면 5,324가구로 이번 주 전체 물량의 55%가량입니다. 9일 1순위를 받는 용인 동일하이빌 파크밸리 2단지는 661가구로, 공공택지에 짓는 민영주택이라 분양가상한제가 적용됩니다. 반도체클러스터 배후 주거지를 노리는 실수요자라면 볼 만한 단지입니다.</p>

  <h3>8일 호반써밋 에디션 위례, 가구가 아니라 '실'로 나온다</h3>
  <p>하남 학암동 위례택지 상업용지에 들어서는 호반써밋 에디션 위례는 결론부터 말하면 아파트 청약과 규칙이 다릅니다. 지하 2층에서 지상 최고 48층, 4개 동에 576실이 공급됩니다. 전용 121㎡A와 121㎡B가 각 284실, 186㎡ 펜트하우스가 8실입니다.</p>
  <p>보도에 따르면 만 19세 이상이면 주택 소유 여부와 관계없이 청약할 수 있고, 당첨자는 추첨으로 뽑습니다. 8일 청약, 11일 발표, 12일 계약 순서이고 입주는 2031년 예정입니다. 청약통장 가점이 낮은 사람에게는 문이 넓어 보이지만, 가구가 아니라 실로 나오는 상품은 대출·세금·전매 조건이 아파트와 다를 수 있습니다. 공고문의 상품 종류부터 확인하십시오.</p>

  <h3>15일 당첨자 발표 6곳, 같은 날이면 한 곳만</h3>
  <p>청약 정보 사이트 정리로는 일광 THE S, 경북도청 푸르지오, 세종 L6·L7블록, 송도 대광로제비앙, 사천 S4블록까지 여섯 곳의 당첨자 발표일이 15일로 같습니다. 발표일이 같은 주택에 두 곳 이상 청약하면 모두 무효가 될 수 있습니다. 같은 세종 단지라도 블록이 다르면 별개의 청약으로 봐야 하니, 블록끼리 중복도 피해야 합니다.</p>
  <p>예를 들어 세종 L6에 넣고 일광 THE S에도 넣었다가 둘 다 붙으면 당첨이 모두 취소될 수 있고, 통장만 날리는 결과가 됩니다. 반대로 발표일이 11일인 위례와 15일인 세종은 날짜가 달라 함께 넣어도 이 규칙에는 걸리지 않습니다. 다만 먼저 발표되는 곳에 당첨됐을 때 뒤 단지 자격에 영향이 있는지는 각 공고문에서 확인하십시오.</p>

  <h3>17일 공고 예정, 디에이치 반포124 분양가 9,768만원</h3>
  <div class="chart" data-img="카드뉴스 4번 · 디에이치 반포124, 17일 공고 예정">
    <h3>디에이치 반포124 남은 일정</h3>
    <h4>분양가 확정 (서초구 심사위)</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 4일</span>
      <span class="desc">3.3㎡당 9,768만원.</span></div>
    <h4>입주자모집공고</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">17일</span>
      <span class="desc">예정, 1순위 날짜는 공고에서.</span></div>
    <h4>특별공급 접수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">28일</span>
      <span class="desc">예정, 구청 협의 중.</span></div>
    <p class="cap">언론 보도(2026년 12월 4~7일) 기준입니다. 공고·특공 날짜는 조합 계획이며 서초구청과 협의 중이라 바뀔 수 있습니다. 처음 보도된 7·8일 일정은 분양가 심의가 늦어지며 밀렸습니다.</p>
  </div>
  <p>이번 주 접수 단지는 아니지만 검색이 가장 많이 몰리는 곳은 서초구 반포동 디에이치 반포124입니다. 서초구 분양가심사위원회가 4일 일반분양가를 3.3㎡당 9,768만원으로 정했습니다. 분양가상한제 단지로는 역대 최고로, 종전 최고였던 래미안 트리니원의 8,484만원보다 1,284만원(15.1%) 높습니다. 전용 84㎡는 약 33억2,000만원으로 예상됩니다.</p>
  <p>일반분양은 특별공급 930가구와 일반공급 871가구를 합쳐 1,801가구이고, 이 가운데 75.4%가 84㎡입니다. 당초 보도는 7일 특공, 8일 1순위였지만 분양가 심의가 늦어지며 17일 공고, 28일 특공으로 밀렸습니다. 1순위 날짜와 당첨자 발표일은 아직 정해지지 않았으니 17일 공고문을 기다려야 합니다.</p>
  <div class="chart" data-img="카드뉴스 5번 · 3.3㎡당 9,768만원, 역대 최고">
    <h3>분양가상한제 단지 3.3㎡당 분양가 (만원)</h3>
    <div class="bar"><label>디에이치 반포124</label>
      <div class="rail"><div class="fill" style="width:100%">9,768</div></div></div>
    <div class="bar"><label>래미안 트리니원</label>
      <div class="rail"><div class="fill gray" style="width:86.9%">8,484</div></div></div>
    <p class="cap">언론 보도(2026년 12월 4일) 기준입니다. 막대 길이는 9,768만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>돈 계산은 단순하지 않습니다. 주택담보대출은 25억원이 넘는 집이면 한도가 2억원이라, 84㎡를 33억2,000만원에 받으면 나머지 31억2,000만원을 자기 돈으로 채워야 합니다. 59㎡도 분양가는 25억원 아래여도 잔금 때 감정가가 25억원을 넘으면 같은 2억원 한도가 적용된다는 보도가 있습니다. 당첨 가점은 69점 안팎이라는 전망이 나옵니다.</p>
  <p>줍줍 쪽도 열기가 이어집니다. 2일 서울 동대문구 청량리 롯데캐슬 하이루체 1가구 무순위 청약에 4만4,669명이 몰렸습니다. 정부는 수도권 규제지역 민간분양의 남은 물량을 LH 등이 먼저 사들여 보편형 공공임대로 돌리는 시행령 개정을 12월에 추진하고 있습니다. 매입 대상과 시점은 아직 정해지지 않았지만, 시행되면 이런 무순위 기회는 줄어들 수 있습니다.</p>

  <h3>12월 둘째 주 청약 일정, 넣기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 12월 둘째 주 청약 넣기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="dw21207-06-check.png" src="../images/cards/report/dw21207-06-check.png" alt="체크포인트 카드 · 1. 발표일 겹침, 2. 접수 단계, 3. 상품 종류" loading="lazy" width="1080" height="1080">
    <figcaption>이번 주 청약을 넣기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>발표일 겹침</strong>. 15일 발표 여섯 곳은 그중 한 곳만 넣습니다. 블록이 달라도 따로 셉니다.</li>
    <li><strong>접수 단계</strong>. 특별공급, 해당지역 1순위, 기타지역 1순위 날짜가 다릅니다. 내 날짜를 공고문에서 확인하십시오.</li>
    <li><strong>상품 종류</strong>. '실'로 나오는 위례, 임대인 브릭스 방배는 아파트 분양과 자격·대출 조건이 다릅니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>12월 둘째 주 청약 일정</strong>은 전국 12곳 9,666가구이고, 세종스마트시티 엘 수자인(2,191가구)·일광 THE S(1,968가구)·경북도청 푸르지오 퍼스티온(1,165가구) 세 곳이 절반을 넘깁니다. 8일이 가장 붐비고, 9일 용인, 11일 방배 청년안심주택이 뒤를 잇습니다. <span class="mark">15일 발표가 겹치는 여섯 곳에는 한 곳만 넣어야 합니다.</span> 디에이치 반포124는 3.3㎡당 9,768만원이 정해졌고 17일 공고에서 1순위 날짜가 나옵니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 접수일·발표일·분양가는 언론 보도와 청약 정보 사이트 정리 기준이며, 최종 일정과 자격은 청약홈과 각 단지 입주자모집공고에서 확인하십시오. 디에이치 반포124 일정은 공고 전 예정입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 리얼투데이 12월 둘째 주 분양 집계(2026-12-05 보도, 뉴스1·서울경제·아시아타임즈) · 디에이치 반포124 분양가 확정 보도(2026-12-04~07, 이투데이·서울경제 등) · 호반써밋 에디션 위례 분양 보도 · 뉴스1 청량리 롯데캐슬 하이루체 무순위 결과(2026-12-03) · 파이낸셜뉴스·헤럴드경제 보편형 공공임대 보도 · 청약홈<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''

for _p in sorted((ROOT / "posts").glob("*.html")):
    if _p.name != DST.name and f"{PRE}-01-cover.png" in _p.read_text(encoding="utf-8"):
        raise SystemExit(f"접두어 {PRE} 를 {_p.name} 이 이미 쓰고 있다.")

src = SRC.read_text(encoding="utf-8")


def cut(text, start, end, block):
    a = text.index(start)
    b = text.index(end, a) + len(end)
    return text[:a] + block + text[b:]


out = cut(src, "<title>", "</script>", HEAD)
out = cut(out, "<header>", "</header>", HEADER)
out = cut(out, '<section id="dashboard">', "</section>", DASH)
out = cut(out, '<section id="cards">', "</section>", CARDS)
out = cut(out, "<article ", "</article>", ARTICLE)
out = cut(out, "<footer>", "</footer>", FOOTER)
out = re.sub(r'<div class="trace"></div>\n\n<section id="insta".*?</section>\n\n<footer>',
             '<div class="trace"></div>\n\n<footer>', out, count=1, flags=re.S)

assert PREV_SLUG not in out
for _b in BANNED:
    assert _b not in out, _b
assert out.count(f"리포트 #{NO}") == 1
assert f"데이터 기준일 {DATE}" in out
assert '</article>\n\n<div class="trace"></div>\n\n<footer>' in out
assert out.count("<script") == out.count("</script>")
for _m in re.finditer(r'<span class="imgslot"[^>]*>', out):
    assert out[_m.end():_m.end() + 7] == "</span>"
assert "—" not in out
assert 'rel="icon"' in out
assert out.count('data-all="theme"') == 1
KW = "12월 둘째 주 청약 일정"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
