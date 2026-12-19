# -*- coding: utf-8 -*-
"""리포트 #165 (2026-12-20 일) 서울 전세 매물 감소 · 신축 전셋값 급등. #164 포스트에 얹었다.

메인 검색어: 서울 전세
글 종류: 일요일 전월세·실거래 사례(비교형).
핫이슈 훑기: 48시간 안 3개 매체 같은 단지·사건 없음(청량리 롯데캐슬 하이루체 줍줍은 12/3, 반포124 특공은 달력 12/27 줄) → 없음.
정책 공지: 최근 3일 안 국토부·SH·LH 주택 보도자료·공고 확인 안 됨(전월세 대책은 '연내 발표 예정' 보도만) → 없음.

수치와 검산
  사건일과 오늘의 간격: 아실 매물 12/15 기준(뉴스1 보도 12월 셋째 주) → 5일.
  서울 아파트 전세 매물 2만2,923건(12/15, 아실), 2년 전보다 약 30% 적다(뉴스1)
  11월 2만1,929건, 1년 전보다 17.2% 감소(서울경제)
  포레온 84㎡ 입주 초 9억 안팎 → 11/17 16억5,000만(서울경제) · 59㎡ 6억 안팎 → 11월 13억
  대시보드(16.5 → 86%): 6 → 31.3 · 13 → 67.8 · 9 → 46.9
  서울 전셋값 올해 누적 9.78% vs 작년 같은 기간 3.21% → 3.05배 ✓ (뉴스1)
  카드4(9.78 → 100): 3.21 → 32.8
  금천 1년 10.34% · 전세가율 64.5%(2019-09 64.9% 이후 최고, 헤럴드경제)
  올해 서울 아파트 전월세 계약 46.5% 갱신
  예시: 5억 전세 × 9.78% = 4,890만 ✓ · 2년 뒤 갱신 5% 상한 → 2,500만

단정하지 않은 것
  · 전월세 대책 발표일·내용 → '연내 예정' 보도만
  · 포레온 계약가 보도마다 다름(16억/16억5,000만) → 둘 다 밝힘
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-19-toheo-extension-6m.html"
SLUG, PRE = "2026-12-20-seoul-jeonse-listings", "js1220"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 165, "2026-12-20"
PREV_SLUG = "toheo-extension-6m"
BANNED = ["8,886", "토지이음"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "서울 전세 매물 30% 줄었다, 신축 전셋값은 고공행진"
DESC = ("서울 전세 매물이 2년 전보다 약 30% 줄었습니다. 올림픽파크 포레온 84㎡ 전셋값은 입주 2년 만에 9억 안팎에서 16억원대로 올랐습니다. "
        "매물, 단지 사례, 올해 상승률, 갱신과 신규 차이, 전세 구할 때 볼 점을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="서울 아파트 전세 매물 2만2,923건, 2년 전보다 약 30% 적다. 올해 전셋값 누적 9.78%, 작년의 3배.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">서울 전세 매물,<br>2년 새 30% 줄었다</h1>
  <p class="sub"><strong>서울 전세</strong> 매물이 2만2,923건까지 줄었습니다. 신축 단지는 2년 만에 전셋값이 7억원 넘게 올랐습니다. <span class="mark">집값은 내리는데 전셋값은 계속 오릅니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/15 기준</div><div class="kw">2만2,923건</div>
      <p>서울 아파트 <strong>전세 매물</strong>.</p></div>
    <div class="kcard"><div class="hot">2년 전 대비</div><div class="kw">약 −30%</div>
      <p>1년 전 대비로는 <strong>−17.2%</strong>(11월).</p></div>
    <div class="kcard"><div class="hot">올해 누적</div><div class="kw">+9.78%</div>
      <p>작년 같은 기간의 <strong>3배</strong>.</p></div>
    <div class="kcard"><div class="hot">갱신 비중</div><div class="kw">46.5%</div>
      <p>올해 서울 아파트 <strong>전월세 계약</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>올림픽파크 포레온 전세 보증금 (억원)</h3>
    <span class="badge">84㎡ 2년 새 +7억원대</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:31.3%">6</div><div class="barv" style="--h:31.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:67.8%">13</div><div class="barv" style="--h:67.8%"></div></div>
      <div class="col dim"><div class="v" style="--h:46.9%">9</div><div class="barv" style="--h:46.9%"></div></div>
      <div class="col"><div class="v" style="--h:86%">16.5</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>59㎡ 입주</span><span>59㎡ 11월</span><span>84㎡ 입주</span><span>84㎡ 11월</span></div>
    <p class="cap">뉴스1·서울경제 보도(국토교통부 실거래가 공개시스템 기준)입니다. 입주 초기 값은 '안팎'으로 보도된 대략값입니다. 막대 길이는 16억5,000만원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 서울 전세 매물 30% 줄었다"),
    ("02-listings", "서울 전세 매물, 2년 새 30% 줄었다"),
    ("03-forest", "포레온 84㎡, 9억에서 16억원대로"),
    ("04-rate", "올해 서울 전셋값, 작년의 3배"),
    ("05-renew", "갱신이냐 신규냐, 값이 갈린다"),
    ("06-check", "서울 전세 구하기 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="서울 전세,서울 전세 매물,전셋값,전세 매물 감소,올림픽파크 포레온,포레온 전세,전세 갱신,계약갱신청구권,금천구 전세,전월세 대책">
  <h2>서울 전세 매물 30% 줄었다, 신축 전셋값은 고공행진</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 서울 전세 매물 30% 줄었다"></span>

  <p><strong>3줄 요약</strong><br>서울 전세 매물이 이달 15일 기준 2만2,923건으로 2년 전보다 약 30% 줄었습니다.<br>올림픽파크 포레온 84㎡ 전셋값은 입주 2년 만에 9억원 안팎에서 16억원대로 올랐고, 서울 전셋값은 올해 누적 9.78% 올라 작년의 3배입니다.<br>내년 봄 이사를 앞둔 세입자라면 갱신과 새 계약의 값 차이부터 따져 봐야 합니다.</p>

  <p>서울 전세 시장이 매매와 반대로 움직이고 있습니다. 부동산 빅데이터 업체 아실에 따르면 이달 15일 기준 서울 아파트 전세 매물은 2만2,923건으로, 2년 전보다 약 30% 적습니다. 11월만 놓고 보면 2만1,929건으로 1년 전보다 17.2% 줄었다는 집계도 나왔습니다. 같은 기간 서울 아파트값은 3주째 내렸는데, 전셋값은 매주 오르고 있습니다.</p>
  <p>매물이 줄어든 이유로는 집주인의 실거주가 가장 많이 꼽힙니다. 서울 전역이 토지거래허가구역으로 묶이면서 집을 산 사람은 2년 동안 직접 살아야 하고, 전세를 끼고 사는 방식이 막혔습니다. 새로 나오는 전세가 줄어든 자리를 기존 세입자의 갱신이 채우면서, 시장에 나오는 물건 자체가 적어졌습니다. 지난 18일 토지거래허가구역이 내년 6월 말까지 연장되면서 이 흐름은 당분간 이어질 가능성이 큽니다.</p>
  <p>영향을 가장 크게 받는 사람은 내년 1~3월 이사철에 계약이 끝나는 세입자입니다. 학군지 수요가 겹치는 겨울방학 전후에는 원래도 전세 찾기가 어려운데, 올해는 출발점부터 매물이 적습니다. 반대로 집주인 입장에서는 세입자를 구하기 쉬운 시장이라, 보증금 협상에서 세입자가 밀리기 쉽습니다.</p>

  <h3>서울 전세 매물, 얼마나 줄었나</h3>
  <div class="chart" data-img="카드뉴스 2번 · 서울 전세 매물, 2년 새 30% 줄었다">
    <h3>서울 아파트 전세 매물</h3>
    <h4>12월 15일 기준</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2만2,923건</span>
      <span class="desc">아실 집계.</span></div>
    <h4>2년 전과 비교</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">약 −30%</span>
      <span class="desc">뉴스1 보도.</span></div>
    <h4>11월, 1년 전과 비교</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">−17.2%</span>
      <span class="desc">2만1,929건.</span></div>
    <p class="cap">아실 집계, 뉴스1·서울경제 보도 기준입니다. 집계 시점과 비교 기간이 서로 달라 두 감소율을 바로 견줄 수는 없습니다.</p>
  </div>
  <p>숫자 두 개를 같이 보면 흐름이 잡힙니다. 1년 사이 17% 남짓, 2년 사이 30% 안팎이 줄었습니다. 매물이 한꺼번에 빠진 것이 아니라 2년 동안 꾸준히 줄어 온 셈입니다. 줄어든 폭은 외곽이 더 큽니다. 금천·동대문·도봉·구로처럼 상대적으로 전셋값이 낮던 구에서는 1년 새 매물이 절반 넘게 사라졌다는 보도가 나왔습니다.</p>
  <p>왜 외곽이 더 많이 줄었을까요. 강남권 전세가 비싸 밀려난 수요가 외곽으로 옮겨 가는데, 외곽은 원래 매물이 많지 않았습니다. 그래서 같은 수요가 들어와도 외곽 매물이 더 빨리 바닥납니다. 금천구는 1년 사이 전셋값이 10.34% 올라 같은 기간 매매가 상승률을 넘었고, 지난달 전세가율은 64.5%로 2019년 9월 이후 가장 높았습니다. 매매가 대비 전셋값 비율이 높아질수록 집값이 조금만 내려도 보증금을 돌려받기 어려워질 수 있으니, 외곽 구축에 들어가는 세입자는 이 숫자를 한 번 보고 가는 편이 좋습니다.</p>

  <h3>올림픽파크 포레온 전세, 2년 새 7억원</h3>
  <span class="imgslot" hidden data-img="카드뉴스 3번 · 포레온 84㎡, 9억에서 16억원대로"></span>
  <p>가장 눈에 띄는 사례는 강동구 둔촌동 올림픽파크 포레온입니다. 2024년 11월 입주할 때 84㎡ 전세는 9억원 안팎에서 계약됐습니다. 1만2,000가구 넘는 대단지에서 한꺼번에 전세가 쏟아졌기 때문입니다. 2년이 지난 지금은 사정이 바뀌었습니다. 같은 면적이 11월 17일 16억5,000만원에 계약됐다는 보도가 있고, 10월 16억원 계약도 확인됩니다. 59㎡도 입주 때 6억원 안팎에서 지난달 13억원으로 올랐습니다.</p>
  <p>입주 초기 전셋값이 쌌던 신축은 2년 뒤가 고비입니다. 첫 세입자들이 계약 만료를 맞는 시점에 집주인이 직접 들어가거나 시세대로 새 세입자를 받으면, 남은 세입자는 몇억원을 더 내거나 집을 비워야 합니다. 포레온 전체에서 지금 나와 있는 전세가 한 자릿수라는 현장 보도도 있었습니다. 새 단지일수록 이 흐름이 빠르게 나타나는 만큼, 2024~2025년 입주한 서울 신축에 전세로 사는 사람은 만료 6개월 전부터 집주인 뜻을 확인해 두는 것이 안전합니다.</p>
  <p>숫자로 비교하면 차이가 더 선명합니다. 84㎡ 기준 입주 때 9억원과 지금 16억5,000만원의 차이는 7억5,000만원입니다. 같은 기간 서울 전체 전셋값 상승률이 한 해 10%가 안 되는 것을 생각하면, 신축 대단지는 입주 직후의 '싼 전세'가 2년 만에 시세를 따라잡으면서 오름폭이 몇 배로 커진 셈입니다. 59㎡는 6억원 안팎에서 13억원으로 두 배 넘게 올라, 작은 면적일수록 오름 비율이 더 컸습니다.</p>

  <h3>서울 전세 상승률, 작년의 3배</h3>
  <div class="chart" data-img="카드뉴스 4번 · 올해 서울 전셋값, 작년의 3배">
    <h3>서울 아파트 전셋값 누적 상승률 (%)</h3>
    <div class="bar"><label>올해</label>
      <div class="rail"><div class="fill" style="width:100%">9.78</div></div></div>
    <div class="bar"><label>작년 같은 기간</label>
      <div class="rail"><div class="fill gray" style="width:32.8%"></div><span class="railval">3.21</span></div></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향 누적치(뉴스1 보도) 기준입니다. 막대 길이는 9.78%를 기준으로 맞췄습니다.</p>
  </div>
  <p>한국부동산원 집계로 서울 아파트 전셋값은 올해 들어 9.78% 올랐습니다. 작년 같은 기간 3.21%의 약 3배입니다. 12월 둘째 주에도 0.10% 올라 전주 0.09%보다 오름폭이 조금 커졌습니다. 같은 주 매매가는 0.10% 내렸으니, 숫자만 놓고 보면 매매와 전세가 정확히 반대 방향으로 같은 폭만큼 움직인 주였습니다.</p>
  <p>생활 단위로 바꿔 보면 체감이 큽니다. 올해 초 5억원이던 전세가 서울 평균만큼 올랐다면 지금은 약 4,890만원이 더 붙은 셈입니다. 2년 계약 기준으로 보면 같은 집에 다시 들어가려면 1년 치 오름폭만으로도 수천만원을 더 마련해야 합니다. 정부는 전월세 안정 방안을 연내에 내놓겠다고 밝혔고, 전월세 안심신탁 같은 정책이 포함될 수 있다는 보도가 있습니다. 다만 발표일과 구체적인 내용은 아직 나오지 않았습니다.</p>
  <p>다음에 볼 날짜는 두 가지입니다. 한국부동산원 주간 아파트가격 동향은 매주 목요일 나오니, 오는 24일 발표에서 전셋값 오름폭이 더 커지는지 보면 됩니다. 그리고 정부 전월세 대책이 연내 나오면 세입자 지원과 공급이 어느 정도인지 확인해야 합니다. 대책이 나오더라도 매물이 바로 늘어나기는 어려우니, 내년 초 계약을 앞둔 사람은 발표를 기다리기보다 지금 조건으로 계획을 세워 두는 편이 낫습니다.</p>

  <h3>갱신이냐 새 계약이냐, 값이 갈린다</h3>
  <div class="chart" data-img="카드뉴스 5번 · 갱신이냐 신규냐, 값이 갈린다">
    <h3>갱신과 신규 계약</h3>
    <h4>올해 서울 아파트 전월세 중 갱신</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">46.5%</span>
      <span class="desc">거의 절반.</span></div>
    <h4>갱신 때 보증금 인상 상한</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">5%</span>
      <span class="desc">계약갱신청구권 1회.</span></div>
    <h4>포레온 신규와 갱신 보증금 차이</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">7.7억</span>
      <span class="desc">보도된 분석.</span></div>
    <p class="cap">갱신 비중과 신규·갱신 격차는 국토교통부 실거래가 공개시스템 전월세 자료를 분석한 보도 기준입니다. 5% 상한은 주택임대차보호법 규정입니다.</p>
  </div>
  <p>올해 서울 아파트 전월세 계약의 46.5%가 갱신계약이었다는 분석이 나왔습니다. 두 건 중 한 건 가까이가 이사 대신 눌러앉기를 택했다는 뜻입니다. 계약갱신청구권을 쓰면 보증금 인상이 5% 안으로 묶이니, 5억원 전세라면 최대 2,500만원만 올려 주면 됩니다. 같은 집이 시장에서 새로 계약되면 그보다 훨씬 비싼 값이 붙는 경우가 많습니다. 포레온은 같은 면적 안에서 새 계약과 갱신 계약의 보증금 차이가 7억7,000만원까지 벌어졌다는 분석도 있었습니다.</p>
  <p>자주 헷갈리는 점은 청구권을 쓸 수 없는 경우입니다. 갱신권은 한 번만 쓸 수 있고, 집주인이나 그 직계가족이 직접 살겠다고 하면 거절될 수 있습니다. 서울 전역이 토지거래허가구역이라 집을 새로 산 사람이 실거주하려는 경우가 늘었고, 그만큼 갱신이 거절되는 사례도 생길 수 있습니다. 내 계약이 첫 계약인지 이미 한 번 갱신한 계약인지, 만료일이 언제인지부터 계약서로 확인해 두면 집주인과 이야기할 때 덜 흔들립니다.</p>
  <p>예를 들어 2년 전 5억원에 들어간 집의 지금 새 계약 시세가 6억원이라면, 갱신하면 5억2,500만원, 이사하면 비슷한 집을 6억원 안팎에 구해야 합니다. 차이는 7,500만원이고 이사비와 중개보수까지 더하면 더 벌어집니다. 갱신권을 아직 쓰지 않았다면 이번에 쓰고, 그다음 계약에서 시장 상황을 다시 보는 것도 방법입니다.</p>

  <h3>서울 전세 구하기 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 서울 전세 구하기 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="js1220-06-check.png" src="../images/cards/report/js1220-06-check.png" alt="체크포인트 카드 · 1. 갱신권 남았나, 2. 전세가율, 3. 만료 6개월 전" loading="lazy" width="1080" height="1080">
    <figcaption>서울 전세 구하기 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>갱신권 남았나</strong>. 첫 계약이면 한 번 쓸 수 있고, 인상은 5% 안입니다.</li>
    <li><strong>전세가율</strong>. 매매가 대비 보증금이 너무 높으면 돌려받기 어려울 수 있습니다.</li>
    <li><strong>만료 6개월 전</strong>. 집주인 실거주 계획부터 물어 둡니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>서울 전세</strong> 매물은 2만2,923건으로 2년 전보다 약 30% 줄었고, 전셋값은 올해 9.78% 올라 작년의 3배입니다. 올림픽파크 포레온 84㎡처럼 입주 2년 차 신축은 전셋값이 7억원 넘게 오른 곳도 나왔습니다. <span class="mark">집값이 내린다고 전셋값까지 내리는 것은 아닙니다.</span> 정부 전월세 대책은 연내 발표 예정이니, 이사를 앞둔 세입자는 갱신권과 만료일부터 챙기고 발표 내용을 한 번 더 보면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 매물 수는 민간 업체(아실) 집계이고, 단지 계약가는 보도된 실거래 기준입니다. 계약갱신청구권 사용 가능 여부는 계약서와 주택임대차보호법을 기준으로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 아실 서울 아파트 전세 매물(2026-12-15, 뉴스1 보도) · 서울경제 11월 전세 매물·포레온 계약(2026-12) · 한국부동산원 주간 아파트가격 동향(12월 둘째 주) · 뉴스1 서울 전셋값 누적 상승률(2026-12) · 헤럴드경제 금천구 전세가율(2026-12) · 국토교통부 실거래가 공개시스템<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''
KW = "서울 전세"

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
