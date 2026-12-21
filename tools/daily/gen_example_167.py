# -*- coding: utf-8 -*-
"""리포트 #167 (2026-12-22 화) 하안주공12단지 재건축 시공사 GS건설. #166을 복제해 교체한다.

메인 검색어: 하안주공12단지
요일 종류: 화요일 재건축 해설형.
핫이슈 훑기: 새 핫이슈 없음(미리내집 823가구는 #166 으로 어제 씀).
정책 공지: 최근 3일 국토부·서울시 새 주택 보도자료 확인 못 함 → 없음.

수치와 검산
  사건일과 오늘의 간격: 전체회의 12/20 → 2일 (GS건설 공시 12/21).
  하안주공12단지: 사업시행자 하나자산신탁, 12/20 토지등소유자 전체회의에서 GS건설 시공자 선정(다수 찬성, 표수 미확인)
  공사비 1조3,781억(GS건설 공시) · 지하 4층~지상 최고 49층 13개 동 3,101가구(최근 보도)
  앞선 보도: 예정 공사비 약 1조2,622억 · 3,354가구 → 차이 원인 미확인
  2차 입찰 예정가격 3.3㎡당 790만원(VAT 별도) · 2차 현설 GS 불참, 2차 입찰 유찰 → 수의계약 전환(하우징타임즈)
  GS건설 올해 정비사업 수주 11조1,688억(11년 만에 기록 경신)
  비교: 하안주공5단지 한화 1조698억 2,886가구(#131) · 6·7단지 IPARK현산 1조1,549억 3,240가구(#140) · 목동12단지 GS 1조7,887억(#136)
  대시보드 세로 (1.7887 → 86): 1.3781 → 66.3 · 1.1549 → 55.5 · 1.0698 → 51.4
  카드3 가로 (3,240 → 100): 3,101 → 95.7 · 2,886 → 89.1
  카드4 가로 (13,781 → 100): 12,622 → 91.6 · 증가 1,159억 +9.2%
  가구당 공사비 13,781/3,101 = 약 4억4,400만 · 6·7단지 약 3억5,600만 · 5단지 약 3억7,000만
  GS 올해 수주 중 비중 13,781/111,688 = 12.3%

단정하지 않은 것
  · 찬성 표수 · 3.3㎡당 계약 단가(790만원은 입찰 예정가격) · 공사비·가구수가 바뀐 이유
  · 착공 시점: 2025년 보도된 하안주공 전체 계획
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-21-mirinae-823-dec-week4.html"
SLUG, PRE = "2026-12-22-hanan12-gs", "h12"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 167, "2026-12-22"
PREV_SLUG = "mirinae-823-dec-week4"
BANNED = ["미리내집", "마곡엠밸리"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "하안주공12단지 재건축, 시공사 GS건설 1조3,781억"
DESC = ("광명 하안주공12단지 재건축 시공사로 GS건설이 12월 20일 토지등소유자 전체회의에서 선정됐습니다. 공사비 1조3,781억원, 지상 최고 49층 3,101가구 계획입니다. "
        "하안주공에서 5단지, 6·7단지에 이어 세 번째 시공사 선정이고 착공까지는 인가 단계가 남았습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="공사비 1조3,781억, 최고 49층 3,101가구 계획. 입찰 유찰 끝에 수의계약으로 GS건설. 하안주공 세 번째 시공사 선정.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">하안주공12단지,<br>시공사는 GS건설</h1>
  <p class="sub">광명 <strong>하안주공12단지</strong> 재건축 시공사로 GS건설이 <strong>12월 20일</strong> 토지등소유자 전체회의에서 선정됐습니다. 공사비는 1조3,781억원으로 하안주공에서 정해진 세 곳 가운데 가장 큽니다. <span class="mark">다만 시공사 선정은 출발선이고, 착공까지는 인가 단계가 남아 있습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/20 전체회의</div><div class="kw">GS건설</div>
      <p>하안주공12단지 <strong>시공사</strong> 선정.</p></div>
    <div class="kcard"><div class="hot">공사비</div><div class="kw">1조3,781억</div>
      <p>GS건설 공시, <strong>본계약</strong>에서 변동.</p></div>
    <div class="kcard"><div class="hot">계획 규모</div><div class="kw">3,101가구</div>
      <p>지하 4층~지상 <strong>49층</strong>, 13개 동.</p></div>
    <div class="kcard"><div class="hot">하안주공</div><div class="kw">3곳째</div>
      <p>5단지, 6·7단지에 이어 <strong>세 번째</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>최근 시공사를 정한 재건축 공사비 (원)</h3>
    <span class="badge">하안주공12단지는 하안주공 세 곳 중 최대</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">1.79조</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:66.3%">1.38조</div><div class="barv" style="--h:66.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:55.5%">1.15조</div><div class="barv" style="--h:55.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:51.4%">1.07조</div><div class="barv" style="--h:51.4%"></div></div>
    </div>
    <div class="collbl"><span>목동12단지</span><span>하안주공12</span><span>하안주공6·7</span><span>하안주공5</span></div>
    <p class="cap">목동12단지(11월, GS건설)·하안주공12단지(12월 20일, GS건설 공시)·하안주공6·7단지(11월, IPARK현대산업개발, 예정 공사비)·하안주공5단지(11월 18일, 한화 건설부문) 보도 금액입니다. 본계약에서 바뀔 수 있습니다. 막대 길이는 최댓값 1조7,887억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 하안주공12단지 시공사 GS건설"),
    ("02-size", "하안주공12단지, 숫자 셋으로 보면"),
    ("03-homes", "하안주공 세 곳, 계획 가구 비교"),
    ("04-cost", "공사비 1조2,622억이 1조3,781억으로"),
    ("05-next", "하안주공12단지, 착공은 아직"),
    ("06-check", "하안주공 소유자가 볼 3가지"),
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

ARTICLE = '''<article data-tags="하안주공12단지,하안주공재건축,광명재건축,하안주공,GS건설,자이,광명하안동,신탁방식재건축,재건축시공사,광명아파트">
  <h2>하안주공12단지 재건축, 시공사 GS건설 1조3,781억</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 하안주공12단지 시공사 GS건설"></span>

  <p><strong>3줄 요약</strong><br>하안주공12단지 재건축 시공사로 GS건설이 12월 20일 토지등소유자 전체회의에서 선정됐습니다.<br>공사비는 1조3,781억원이고, 지하 4층~지상 최고 49층 13개 동 3,101가구를 짓는 계획입니다.<br>5단지, 6·7단지에 이어 하안주공에서 세 번째 시공사 선정이지만, 착공까지는 사업시행인가와 관리처분 단계가 남아 있습니다.</p>

  <p>하안주공12단지 시공사가 정해졌습니다. 경기 광명시 하안동 하안주공12단지 재건축 사업시행자인 하나자산신탁이 12월 20일 토지등소유자 전체회의를 열었고, 개표 결과 우선협상대상자였던 GS건설이 다수의 찬성표로 시공자 지위를 얻었습니다. GS건설은 21일 공시로 이 사실을 알렸습니다. <span class="mark">11월 5단지(한화)와 6·7단지(IPARK현산)에 이어 한 달 남짓 사이 하안주공에서 세 번째로 시공사가 정해졌습니다.</span></p>

  <h3>하안주공12단지 시공사, GS건설로 정해졌다</h3>
  <div class="chart" data-img="카드뉴스 2번 · 하안주공12단지, 숫자 셋으로 보면">
    <h3>하안주공12단지 재건축 계획 (보도 기준)</h3>
    <h4>공사비</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1조3,781억</span>
      <span class="desc">GS건설 공시 금액, 본계약에서 바뀔 수 있다.</span></div>
    <h4>계획 가구</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3,101</span>
      <span class="desc">앞선 보도는 3,354가구. 인가 단계에서 바뀐다.</span></div>
    <h4>최고 층수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">49층</span>
      <span class="desc">지하 4층~지상 49층, 13개 동 계획.</span></div>
    <p class="cap">GS건설 공시(2026년 12월 21일)·한스경제·위클리한국주택경제신문 보도 기준입니다. 계획 가구수와 층수는 확정 전입니다.</p>
  </div>
  <p>결론부터 말하면 공사비 1조3,781억원, 49층 3,101가구 계획입니다. 하안주공에서 먼저 시공사를 정한 두 곳과 견주면 공사비도 가장 크고 층수도 가장 높습니다. 5단지는 45층, 6·7단지는 44층 계획이었습니다. 하안주공 일대에서 가장 높은 단지가 될 수 있다는 뜻이지만, 층수와 가구수는 계획 숫자라 사업시행인가 단계에서 다시 바뀔 수 있습니다.</p>
  <p>이 단지도 조합이 아니라 신탁 방식입니다. 사업시행자가 하나자산신탁이고, 그래서 총회가 아니라 '토지등소유자 전체회의'라는 이름으로 시공사를 골랐습니다. 하안주공 재건축은 1·2단지와 8단지를 빼고 대부분 신탁 방식으로 추진된다고 2025년 9월 보도됐습니다. 12단지는 2025년 12월 정비구역과 사업시행자 지정이 고시됐으니, 1년 만에 시공사까지 온 셈입니다.</p>
  <p>신탁 방식은 조합을 따로 만들지 않아 초기 절차가 빠른 대신 신탁사에 수수료를 냅니다. 소유자 입장에서는 이 수수료도 나중에 분담금 계산에 들어가는 비용입니다. 하안주공처럼 여러 단지가 비슷한 시기에 움직이는 곳에서는 신탁 방식이 속도를 내는 데 도움이 됐다는 평가가 나옵니다.</p>
  <p>GS건설 쪽에서도 의미가 있는 수주입니다. GS건설은 올해 정비사업에서 11조1,688억원을 따내 11년 만에 기록을 다시 썼다고 전해졌습니다. 하안주공12단지 한 곳이 그중 12.3%입니다. 목동12단지(1조7,887억원)에 이어 경기권 대단지를 하나 더 확보한 셈입니다.</p>

  <h3>하안주공 세 곳, 계획 가구 비교</h3>
  <div class="chart" data-img="카드뉴스 3번 · 하안주공 세 곳, 계획 가구 비교">
    <h3>시공사를 정한 하안주공 단지별 계획 가구</h3>
    <div class="bar"><label>6·7단지</label>
      <div class="rail"><div class="fill gray" style="width:100%">3,240</div></div></div>
    <div class="bar"><label>12단지</label>
      <div class="rail"><div class="fill" style="width:95.7%">3,101</div></div></div>
    <div class="bar"><label>5단지</label>
      <div class="rail"><div class="fill gray" style="width:89.1%">2,886</div></div></div>
    <p class="cap">하안주공5단지(서울경제 11월)·6·7단지(MTN 9월)·12단지(12월 보도) 계획 가구 기준입니다. 모두 확정 전입니다. 막대 길이는 최댓값 3,240가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>가구수만 보면 세 곳이 3,000가구 안팎으로 비슷합니다. 6·7단지는 두 단지를 묶은 통합 재건축이라 3,240가구로 가장 많고, 12단지가 3,101가구, 5단지가 2,886가구입니다. 세 곳을 합치면 9,000가구가 넘는 새 아파트가 하안동에 들어서는 계획입니다.</p>
  <p>가구당으로 나눠 보면 차이가 보입니다. 12단지 공사비 1조3,781억원을 3,101가구로 나누면 한 가구에 약 4억4,400만원꼴입니다. 6·7단지는 약 3억5,600만원, 5단지는 약 3억7,000만원이었습니다. 12단지가 한 가구에 7,000만원 넘게 더 드는 셈인데, 더 높은 층수와 지하 4층 설계가 공사비를 끌어올렸을 가능성이 있습니다. 다만 정확한 이유는 아직 공개되지 않았습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 공사비는 건설사가 받는 돈이지 분양가도, 분담금도 아닙니다. 소유자가 실제로 낼 돈은 공사비에서 일반분양 수입을 빼고 이주비 이자와 신탁 수수료를 더해야 나오고, 이 계산은 관리처분계획 단계에서 처음 구체적인 숫자로 나옵니다.</p>

  <h3>하안주공12단지 공사비, 입찰 때보다 늘었다</h3>
  <div class="chart" data-img="카드뉴스 4번 · 공사비 1조2,622억이 1조3,781억으로">
    <h3>하안주공12단지 공사비 (보도 시점별, 원)</h3>
    <div class="bar"><label>이번 선정</label>
      <div class="rail"><div class="fill" style="width:100%">1조3,781억</div></div></div>
    <div class="bar"><label>앞선 보도</label>
      <div class="rail"><div class="fill gray" style="width:91.6%">1조2,622억</div></div></div>
    <p class="cap">앞선 보도는 입찰 단계의 예정 공사비, 이번 선정은 GS건설 공시 금액입니다. 막대 길이는 최댓값 1조3,781억원을 기준으로 맞췄습니다.</p>
  </div>
  <p>공사비는 입찰 때보다 1,159억원, 9.2% 늘었습니다. 입찰 단계에서는 예정 공사비가 약 1조2,622억원으로 보도됐고, 이번 선정 금액은 1조3,781억원입니다. 반대로 가구수는 3,354가구에서 3,101가구로 줄어든 숫자가 나왔습니다. 공사비는 늘고 가구수는 줄어든 이유가 설계 변경인지 집계 기준 차이인지는 아직 확인되지 않았습니다.</p>
  <p>늘어난 1,159억원을 계획 가구수 3,101가구로 나누면 한 가구에 약 3,700만원꼴입니다. 공사비가 오르면 그만큼 일반분양 수입으로 메워야 할 몫이 커지고, 모자라면 소유자 분담금으로 넘어옵니다. 본계약에서 이 금액이 그대로 갈지, 물가 반영으로 더 오를지가 소유자에게는 가장 큰 관심사입니다.</p>
  <p>입찰 과정도 순탄하지는 않았습니다. 2차 입찰 때 사업시행자가 제시한 예정가격은 3.3㎡당 790만원(부가세 별도)이었습니다. 2차 현장설명회에 GS건설이 들어오지 않아 2차 입찰이 유찰됐고, 이후 수의계약으로 방향을 틀었다고 보도됐습니다. 경쟁 입찰이 두 번 성립하지 않으면 한 건설사와 협상할 수 있는데, 5단지와 6·7단지도 비슷한 길을 걸었습니다.</p>
  <p>비교할 숫자가 하나 더 있습니다. 5단지 입찰 때 신탁사가 제시한 공사비는 3.3㎡당 800만원이었고, 서울 목동4단지는 1,010만원 수준이었습니다. 하안주공 단지들은 서울 대표 단지보다 단가가 낮게 잡혔고, 그래서 건설사들이 입찰에 선뜻 나서지 않았다는 분석이 나왔습니다. 12단지의 최종 3.3㎡당 계약 단가는 본계약에서 정해집니다.</p>

  <h3>하안주공12단지, 착공은 아직 멀었다</h3>
  <div class="chart" data-img="카드뉴스 5번 · 하안주공12단지, 착공은 아직">
    <h3>하안주공 재건축 남은 단계 (2025년 보도 계획)</h3>
    <h4>사업시행인가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2027년</span>
      <span class="desc">설계·가구수가 여기서 굳는다.</span></div>
    <h4>관리처분인가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2028년</span>
      <span class="desc">분담금이 숫자로 나온다.</span></div>
    <h4>착공</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">2030년</span>
      <span class="desc">하안주공 전체 계획, 12단지 확정 일정 아님.</span></div>
    <p class="cap">아시아경제(2025년 9월) 보도의 하안주공 재건축 전체 일정 계획입니다. 단지별 실제 일정은 사업시행자와 광명시 고시로 확인하십시오.</p>
  </div>
  <p>시공사 선정은 출발선입니다. 2025년 보도된 하안주공 재건축 계획은 2027년 사업시행인가, 2028년 관리처분인가를 거쳐 2030년 착공하는 일정입니다. 이 일정은 하안주공 전체를 놓고 세운 계획이라 12단지만의 확정 일정이 아니고, 인허가와 이주가 늦어지면 뒤로 밀립니다.</p>
  <p>하안주공 12개 단지 가운데 시공사를 정한 곳은 이제 5단지, 6·7단지, 12단지 세 곳입니다. 8단지는 2025년 9월 조합설립추진위원회 승인을 받아 조합 방식으로 가고 있습니다. 먼저 정해진 세 곳의 공사비와 계약 조건이 남은 단지 입찰의 기준점이 될 가능성이 큽니다. 특히 12단지 가구당 공사비가 앞선 두 곳보다 높게 나온 만큼, 다음 입찰 단지의 예정가격이 오를지도 볼 대목입니다.</p>
  <p>이 단계에서 매수를 고민한다면 따로 봐야 할 것이 있습니다. 재건축 단지의 거래 제한과 입주권 요건은 단계마다 다르고, 신탁 방식은 조합 방식과 절차가 조금 다릅니다. 일반론으로 판단하지 말고 사업시행자와 광명시 재건축 담당 부서에 직접 확인하는 게 맞습니다.</p>
  <p>앞으로 볼 날짜는 두 가지입니다. 하나는 하나자산신탁과 GS건설이 맺을 본계약 시점이고, 다른 하나는 사업시행인가 신청 시점입니다. 본계약에서 3.3㎡당 단가와 물가 반영 조건이 정해지고, 사업시행인가 신청 때 가구수와 평형 구성이 처음 공식 서류로 나옵니다. 두 날짜 모두 아직 발표되지 않았습니다.</p>

  <h3>하안주공 소유자가 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 하안주공 소유자가 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="h12-06-check.png" src="../images/cards/report/h12-06-check.png" alt="체크포인트 카드 · 1. 본계약 공사비, 2. 계획 가구수는 확정 전, 3. 다음 단계 일정" loading="lazy" width="1080" height="1080">
    <figcaption>하안주공12단지 시공사 선정 뒤, 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>본계약 공사비</strong>. 1조3,781억원은 선정 시점 금액입니다. 3.3㎡당 단가와 물가 반영 조건은 본계약에서 정해집니다.</li>
    <li><strong>계획 가구수는 확정 전</strong>. 3,101가구와 49층은 계획이고, 앞선 보도(3,354가구)와도 다릅니다. 사업시행인가에서 굳습니다.</li>
    <li><strong>다음 단계 일정</strong>. 착공 2030년은 하안주공 전체 계획입니다. 단지 일정은 사업시행자 공지와 광명시 고시로 보십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>하안주공12단지</strong> 재건축 시공사로 GS건설이 12월 20일 선정됐습니다. 공사비 1조3,781억원에 지하 4층~지상 최고 49층 3,101가구를 짓는 계획으로, 하안주공에서 시공사를 정한 세 곳 가운데 공사비가 가장 큽니다. <span class="mark">한 달 남짓 사이 세 곳이 시공사를 정하면서 하안주공 재건축이 속도를 내는 모습입니다.</span> 다만 착공까지는 사업시행인가와 관리처분이 남아 있고, 가구수와 공사비는 그 과정에서 바뀔 수 있습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 공사비와 가구수·층수는 공시·보도 기준이며 본계약과 인가 단계에서 바뀔 수 있습니다. 착공 일정은 2025년 보도된 하안주공 전체 계획으로 12단지 확정 일정이 아닙니다. 거래 제한과 입주권 요건은 사업시행자와 광명시에 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: GS건설 공시 하안주공12단지 시공자 선정(2026-12-21) · 한스경제·위클리한국주택경제신문·디지털투데이 하안주공12단지 시공사 선정(2026-12-20~21) · 하우징타임즈 하안주공12단지 2차 입찰 유찰·수의계약 전환(2026) · 서울경제 하안주공5단지·목동12단지 시공사 선정(2026-11) · MTN 하안주공6·7단지(2026-09) · 아시아경제 하안주공 재건축 일정(2025-09)<br>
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
for v, h in ((1.3781, 66.3), (1.1549, 55.5), (1.0698, 51.4)):
    assert round(v / 1.7887 * 86, 1) == h
assert round(3101 / 3240 * 100, 1) == 95.7 and round(2886 / 3240 * 100, 1) == 89.1
assert round(12622 / 13781 * 100, 1) == 91.6 and round((13781 - 12622) / 12622 * 100, 1) == 9.2
assert round(13781 / 111688 * 100, 1) == 12.3
KW = "하안주공12단지"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 1)[1].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
body = re.sub(r"<div class=\"note\">.*?</div>", "", art0, flags=re.S)
txt = re.sub(r"<[^>]+>", "", body.split("</div>\n  <span class=\"imgslot\"", 1)[-1])
print("본문 공백 제외 약", len(re.sub(r"\s", "", txt)))
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
