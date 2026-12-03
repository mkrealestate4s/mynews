# -*- coding: utf-8 -*-
"""리포트 #148 (2026-12-04 금) 서울 아파트값 95주 만에 하락, 전셋값은 95주째 상승. #147 포스트에 #141 블록을 얹었다.

메인 검색어: 서울 아파트값
요일 종류: 금요일 주의형(해설형). "집값이 내렸다 = 전세도 내린다"가 아니라는 반전.
핫이슈 훑기: 서울 아파트값 95주 만에 하락(한국경제·서울경제·파이낸셜뉴스·이데일리 12/3) → 오늘 씀.
  청량리 롯데캐슬 하이루체 줍줍 4만4,669명(파이낸셜뉴스·뉴스1)은 결과 기사이고 이번 주 청약 2편(#143·#147)이 차서 제외.
  여의도 삼익·은하 시공사 총회 12/4·5(한국경제 12/2)는 1개 매체라 다음 화요일 후보.

수치와 검산
  사건일과 오늘의 간격: 발표 12/3 → 1일.
  11월 다섯째 주(11/30 기준): 서울 매매 −0.01%(전주 +0.01%), 95주 만에 하락 전환
  송파 −0.57%(전주 −0.50%) · 강남 −0.35% · 서초 −0.28% · 마포 하락 전환(한강벨트 확산)
  노원 +0.27 → +0.21 · 성북 +0.33 → +0.20 · 중랑 +0.20
  전세: 서울 +0.09%(전주 +0.14%), 95주 연속 상승 · 성북 +0.24 · 도봉 +0.23 · 금천 +0.21
  올해 누적(서울경제 12/3): 서울 전세 9.68% · 매매 8.91% · 성북 전세 17.2% · 노원 16.18%
  대시보드 세로 (17.2 → 86): 9.68 → 48.4 · 8.91 → 44.5
  카드3 가로 (0.57 → 100): 0.35 → 61.4 · 0.28 → 49.1
  송파 4주 합 0.35+0.42+0.50+0.57 = 1.84% · 20억 × 1.84% = 3,680만원
  예시 계산: 20억 × 0.57% = 1,140만원 · 5억 × 0.24% = 120만원 · 5억 × 17.2% = 8,600만원

단정하지 않은 것
  · 하락한 구 개수: 매체마다 달라 쓰지 않는다 · 하락 원인: 보도가 꼽은 요인으로만 쓴다
  · 다음 발표 12/10: 매주 목요일 관행 기준 '예정' · 토지거래허가구역 연장: 국토부 "검토 중"(헤럴드경제)
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-03-banpo124-price-review.html"
SLUG, PRE = "2026-12-04-seoul-95weeks", "s95w"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 148, "2026-12-04"
PREV_SLUG = "banpo124-price-review"
BANNED = ["반포124", "원베일리"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "서울 아파트값 95주 만에 하락, 전셋값은 아닙니다"
DESC = ("한국부동산원 11월 다섯째 주 조사에서 서울 아파트값이 0.01% 내려 95주 만에 하락으로 돌아섰습니다. "
        "송파는 0.57% 떨어졌지만 전셋값은 0.09% 올라 95주째 상승입니다. 매매와 전세가 갈린 이유와 12월에 볼 날짜를 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="서울 매매 −0.01%, 95주 만에 하락. 송파 −0.57%. 전셋값은 +0.09%로 95주째 상승. 올해 전세 9.68%가 매매 8.91%보다 더 올랐다.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">집값은 내렸고,<br>전세는 또 올랐다</h1>
  <p class="sub">한국부동산원 11월 다섯째 주 조사에서 <strong>서울 아파트값</strong>이 0.01% 내려 95주 만에 하락으로 돌아섰습니다. 송파는 <strong>0.57%</strong> 떨어졌습니다. <span class="mark">같은 주 전셋값은 0.09% 올라 95주째 상승입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/3 발표</div><div class="kw">서울 −0.01%</div>
      <p><strong>95주 만에</strong> 하락 전환.</p></div>
    <div class="kcard"><div class="hot">최대 하락</div><div class="kw">송파 −0.57%</div>
      <p>전주 −0.50%보다 <strong>더 커졌다</strong>.</p></div>
    <div class="kcard"><div class="hot">전셋값</div><div class="kw">+0.09%</div>
      <p><strong>95주째</strong> 상승.</p></div>
    <div class="kcard"><div class="hot">전세 상승 1위</div><div class="kw">성북 +0.24%</div>
      <p>도봉·금천이 <strong>뒤를 이었다</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>2026년 서울 아파트 누적 변동률 (%)</h3>
    <span class="badge">올해는 전세가 더 올랐다</span>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:86%">+17.2</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:48.4%">+9.68</div><div class="barv" style="--h:48.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:44.5%">+8.91</div><div class="barv" style="--h:44.5%"></div></div>
    </div>
    <div class="collbl"><span>성북 전세</span><span>서울 전세</span><span>서울 매매</span></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향을 바탕으로 한 서울경제 보도(2026년 12월 3일) 기준 올해 누적입니다. 막대 길이는 최댓값 17.2%를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 서울 아파트값 95주 만에 하락, 전셋값은 상승"),
    ("02-dates", "서울 아파트값, 12월에 볼 날짜 3개"),
    ("03-gangnam", "강남3구가 하락을 이끌었다"),
    ("04-outer", "노원·성북은 아직 오르지만 폭이 줄었다"),
    ("05-jeonse", "전셋값은 95주째 올랐다"),
    ("06-check", "집 보러 가기 전 3가지"),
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

ARTICLE = '''<article data-tags="서울 아파트값,서울아파트값하락,서울전셋값,부동산원주간동향,송파아파트값,강남아파트값,성북전세,노원전세,토지거래허가구역,전세난">
  <h2>서울 아파트값 95주 만에 하락, 전셋값은 아닙니다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 서울 아파트값 95주 만에 하락, 전셋값은 상승"></span>

  <p><strong>3줄 요약</strong><br>한국부동산원 11월 다섯째 주 조사에서 서울 아파트값이 0.01% 내려 95주 만에 하락으로 돌아섰습니다.<br>송파 0.57%, 강남 0.35%, 서초 0.28%로 강남3구가 하락을 이끌었고 마포도 하락으로 바뀌었습니다.<br>같은 주 서울 아파트 전셋값은 0.09% 올라 95주째 상승했고, 올해 누적으로는 전세가 매매보다 더 올랐습니다.</p>

  <p>서울 아파트값이 95주 만에 내렸습니다. 한국부동산원이 12월 3일 발표한 주간 아파트가격 동향(11월 30일 기준)에서 서울은 0.01% 하락했습니다. 전주 0.01% 상승에서 방향이 바뀐 것으로, 2025년 2월 이후 처음입니다. <span class="mark">다만 같은 주 전셋값은 0.09% 올라 95주째 상승을 이어 갔습니다.</span> 집값이 꺾였다는 소식이 전세까지 싸진다는 뜻은 아니라는 얘기입니다.</p>

  <h3>서울 아파트값, 12월에 볼 날짜 3개</h3>
  <div class="chart" data-img="카드뉴스 2번 · 서울 아파트값, 12월에 볼 날짜 3개">
    <h3>서울 아파트값 12월 달력</h3>
    <h4>부동산원 다음 주간 발표</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 10일</span>
      <span class="desc">하락이 두 주째로 이어지는지.</span></div>
    <h4>토지거래허가구역 지정 기한</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">12월 31일</span>
      <span class="desc">국토부는 연장 여부 검토 중.</span></div>
    <h4>비거주 1주택자 전세대출 제한</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월 1일</span>
      <span class="desc">2027년 시행, 세입자 쪽 변수.</span></div>
    <p class="cap">발표일은 부동산원이 매주 목요일 공개해 온 관행 기준 예정일입니다. 토지거래허가구역 기한은 지정 공고, 전세대출 제한은 금융위원회 8월 금융 종합대책 기준입니다.</p>
  </div>
  <p>결론부터 말하면 이번 하락이 한 번에 그칠지는 다음 주 숫자를 봐야 압니다. 12월 10일 발표에서 서울이 다시 하락하면 두 주 연속이 되고, 보합이나 상승으로 돌아오면 이번 주는 일시적인 숫자로 남습니다. 0.01%는 지수상 가장 작은 움직임이라 한 주만으로 방향을 단정하기는 어렵습니다.</p>
  <p>두 번째는 연말입니다. 2025년 10·15 대책으로 묶인 서울 전역과 경기 12곳의 토지거래허가구역 지정 기한이 12월 31일입니다. 국토교통부는 시장 상황을 보고 연장 여부를 검토하겠다는 입장만 밝혔습니다. 허가구역에서는 실거주 목적이 아니면 아파트를 사기 어렵기 때문에, 연장되면 매수 수요가 계속 묶이고 풀리면 갭투자가 다시 가능해집니다.</p>
  <p>세 번째는 2027년 1월 1일 비거주 1주택자 전세대출 제한입니다. 수도권에 집이 있으면서 그 집에 살지 않는 사람은 새 전세대출과 만기 연장이 막힙니다. 금융위원회는 영향받는 대출을 6만건, 9조3천억원 규모로 봤습니다. 전세를 구하는 쪽 사정이 바뀌는 일이라 내년 초 전셋값 흐름에 영향을 줄 수 있습니다.</p>

  <h3>송파 0.57%, 강남3구가 서울 아파트값 하락을 이끌었다</h3>
  <div class="chart" data-img="카드뉴스 3번 · 강남3구가 하락을 이끌었다">
    <h3>11월 다섯째 주 아파트 매매가격 하락률 (%)</h3>
    <div class="bar"><label>송파</label>
      <div class="rail"><div class="fill" style="width:100%">−0.57</div></div></div>
    <div class="bar"><label>강남</label>
      <div class="rail"><div class="fill gray" style="width:61.4%">−0.35</div></div></div>
    <div class="bar"><label>서초</label>
      <div class="rail"><div class="fill gray" style="width:49.1%">−0.28</div></div></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향(11월 30일 기준) 보도 기준입니다. 막대 길이는 하락폭 최댓값 0.57%를 기준으로 맞췄습니다.</p>
  </div>
  <p>하락은 강남3구에서 가장 컸습니다. 송파는 0.57% 내려 전주 0.50%보다 낙폭이 더 커졌고, 4주째 하락폭이 매주 커지고 있습니다. 강남은 0.35%, 서초는 0.28% 내렸습니다. 한국경제는 한때 42억원까지 거래됐던 은마아파트도 가격이 내려왔다고 전했습니다.</p>
  <p>숫자로 감을 잡아 보겠습니다. 20억원짜리 송파 아파트라면 0.57%는 한 주에 1,140만원입니다. 다만 주간 동향은 표본 단지의 호가와 거래를 바탕으로 낸 지수라 내 집 값이 정확히 그만큼 움직였다는 뜻은 아닙니다. 거래가 적은 시기에는 몇 건의 급매가 지수를 크게 끌어내리기도 합니다.</p>
  <p>송파 흐름을 4주로 이어 보면 11월 9일 기준 0.35%, 16일 0.42%, 23일 0.50%, 30일 0.57%로 하락폭이 매주 0.07~0.08%포인트씩 커졌습니다. 네 주를 단순히 더하면 1.84%, 20억원 아파트 기준으로 약 3,680만원입니다. 표본 지수를 단순 합산한 값이라 실제 거래 가격과는 차이가 날 수 있지만, 방향이 한 달째 같다는 점은 분명합니다.</p>
  <p>하락은 한강변으로도 번졌습니다. 파이낸셜뉴스는 마포가 이번 주 하락으로 돌아서면서 용산·성동·동작·강동 등 한강벨트 전반이 약세라고 보도했습니다. 지난주까지 오르던 구가 하나씩 하락으로 넘어가는 모양새입니다.</p>
  <p>원인으로는 고강도 대출 규제와 금리 인상, 늘어난 매물이 꼽힙니다. 수도권 규제지역에서 주택담보대출 한도는 시가 15억원 이하 6억원, 25억원 초과 2억원입니다. 20억원이 넘는 강남권 아파트는 현금이 많아야 살 수 있어 사려는 사람 자체가 줄었다는 분석이 많습니다. 누가 영향을 받는지 보면, 강남권 집을 팔고 갈아타려던 1주택자가 먼저입니다. 파는 날과 사는 날이 몇 주만 벌어져도 계산이 달라집니다.</p>

  <h3>노원·성북은 아직 오르지만 폭이 줄었다</h3>
  <div class="chart" data-img="카드뉴스 4번 · 노원·성북은 아직 오르지만 폭이 줄었다">
    <h3>서울 외곽 아파트 매매 변동률 (보도 기준)</h3>
    <h4>노원</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">+0.21%</span>
      <span class="desc">전주 +0.27%에서 줄었다.</span></div>
    <h4>성북</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">+0.20%</span>
      <span class="desc">전주 +0.33%, 서울 1위였다.</span></div>
    <h4>중랑</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">+0.20%</span>
      <span class="desc">외곽 상승은 아직 이어진다.</span></div>
    <p class="cap">한국부동산원 주간 동향(11월 23일·30일 기준) 보도 기준입니다. 개별 거래는 국토부 실거래가 공개시스템에서 확인하십시오.</p>
  </div>
  <p>서울 외곽은 아직 오르고 있습니다. 노원은 0.21%, 성북은 0.20%, 중랑은 0.20% 올랐습니다. 다만 노원은 전주 0.27%, 성북은 0.33%에서 오름폭이 줄었습니다. 지난주 서울 1위였던 성북의 오름폭이 한 주 만에 3분의 1 넘게 줄어든 셈입니다.</p>
  <p>10억원짜리 성북 아파트라면 0.20%는 한 주에 200만원입니다. 송파 20억원 아파트가 1,140만원 빠지는 동안 성북 10억원 아파트는 200만원 오른 셈입니다. 대출 한도 6억원 안쪽에서 살 수 있는 가격대라 실수요가 이쪽으로 옮겨 왔다는 해석이 몇 주째 나오고 있습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 서울이 0.01% 내렸다고 서울 모든 곳이 내린 건 아닙니다. 서울 평균은 25개 구를 합친 값이라, 강남권이 크게 내리고 외곽이 조금씩 오르면 평균은 0 근처에 머뭅니다. 이번 주는 그 균형이 처음으로 하락 쪽으로 기운 것입니다. 내가 보는 동네가 어느 쪽인지 구 단위 숫자를 따로 봐야 하는 이유입니다.</p>

  <h3>서울 아파트값 내려도 전셋값은 95주째 올랐다</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 전셋값은 95주째 올랐다"></span>
  <p>전셋값은 반대로 움직였습니다. 이번 주 서울 아파트 전셋값은 0.09% 올라 95주 연속 상승했습니다. 전주 0.14%보다 오름폭은 줄었지만 방향은 그대로입니다. 구별로는 성북 0.24%, 도봉 0.23%, 금천 0.21% 순으로 강북과 서남권이 높았습니다.</p>
  <p>올해 전체로 보면 차이가 더 분명합니다. 서울경제 보도에 따르면 올해 서울 아파트 전셋값은 9.68% 올라 매매 8.91%보다 많이 올랐습니다. 성북은 17.2%, 노원은 16.18%로 서울 평균의 두 배 가까이 올랐습니다. 5억원 전세였다면 성북 기준으로 올해만 8,600만원쯤 오른 셈입니다.</p>
  <p>누가 영향을 받는지 보면, 내년 봄 전세 만기를 앞둔 강북 세입자가 가장 먼저입니다. 갱신청구권을 쓰면 인상률이 5% 이내로 묶이지만, 새 집을 구할 때는 오른 시세를 그대로 맞닥뜨립니다. 보도들은 입주 물량이 줄고 매물이 귀해 전셋값 상승이 쉽게 꺾이지 않을 것으로 봅니다. 여기에 1월부터 비거주 1주택자 전세대출 제한이 시행되면 집주인이 세를 놓는 방식도 달라질 수 있습니다.</p>
  <p>자주 헷갈리는 점이 또 하나 있습니다. 매매가 내리면 전세도 따라 내린다고 생각하기 쉽지만, 이번 주처럼 반대로 움직이는 때가 있습니다. 집을 사려던 사람이 값이 더 내리기를 기다리며 전세에 머무르면 전세를 찾는 사람은 오히려 늘어납니다. 대출 규제로 집을 사기 어려워진 사람도 마찬가지입니다. 매매가 약할 때 전셋값이 버티는 이유로 자주 꼽히는 설명입니다.</p>
  <p>다음에 열릴 숫자는 12월 중순 국토부 실거래 11월 확정치입니다. 주간 동향이 표본 지수라면, 실거래 확정치는 실제로 몇 건이 얼마에 팔렸는지를 보여 줍니다. 이번 하락이 실제 거래 가격에서도 같은 방향인지 그때 다시 확인할 수 있습니다.</p>

  <h3>서울 아파트 보러 가기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 집 보러 가기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="s95w-06-check.png" src="../images/cards/report/s95w-06-check.png" alt="체크포인트 카드 · 1. 구 단위 숫자, 2. 대출 한도 구간, 3. 12월 날짜" loading="lazy" width="1080" height="1080">
    <figcaption>서울 아파트를 보기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>구 단위 숫자</strong>. 서울 평균 0.01%는 강남권 하락과 외곽 상승을 합친 값입니다. 관심 구와 단지는 따로 보십시오.</li>
    <li><strong>대출 한도 구간</strong>. 시가 15억원 이하 6억원, 25억원 초과 2억원입니다. 같은 구라도 단지마다 구간이 다릅니다.</li>
    <li><strong>12월 날짜</strong>. 12월 10일 다음 주간 발표, 12월 31일 토지거래허가구역 기한을 달력에 적어 두십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>서울 아파트값</strong>은 11월 다섯째 주 0.01% 내려 95주 만에 하락으로 돌아섰습니다. 송파 0.57%를 비롯해 강남3구가 하락을 이끌었고, 노원·성북은 아직 오르지만 오름폭이 줄었습니다. <span class="mark">같은 주 전셋값은 0.09% 올라 95주째 상승했고, 올해 누적으로는 전세가 매매보다 더 올랐습니다.</span> 12월 10일 발표와 연말 토지거래허가구역 연장 여부가 다음 방향을 가를 날짜입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 주간 변동률은 한국부동산원 표본 지수로 개별 단지 가격과 다를 수 있습니다. 12월 10일 발표일은 관행 기준 예정일이며, 토지거래허가구역 연장 여부는 발표 전입니다. 개별 거래는 국토부 실거래가 공개시스템에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 한국부동산원 주간 아파트가격 동향(2026-11-30 기준) · 한국경제·서울경제·파이낸셜뉴스·이데일리 11월 다섯째 주 동향(2026-12-03) · 헤럴드경제 토지거래허가구역 연장 검토(2026-11) · 금융위원회 금융 종합대책(2026-08-13)<br>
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
KW = "서울 아파트값"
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
