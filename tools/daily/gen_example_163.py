# -*- coding: utf-8 -*-
"""리포트 #163 (2026-12-18 금 · 주의형 해설형) 송파 아파트값 −0.76%, 서울 낙폭 두 배. #162 포스트에 얹었다.

메인 검색어: 송파 아파트값
글 종류: 금요일 주의형(해설형). "주간 하락률 = 내 집값 하락"이 아니라는 점, 호가와 실거래 구분.
핫이슈 훑기: 서울 아파트값 −0.10% 3년8개월 최대 낙폭·송파 −0.76%(헤럴드경제·파이낸셜뉴스·서울경제·아시아경제·한국경제 12/17) → 오늘 씀.
정책 공지: 국토부 도시정비법 시행령 입법예고(12/16~1/25, 소형 2/3 이상 공원·녹지 3→2㎡) → 다음 제도 글 한 섹션으로.

수치와 검산
  사건일과 오늘의 간격: 부동산원 주간 동향 발표 12/17 → 1일 (12/14 기준).
  서울 −0.01%(11/30) → −0.05%(12/7) → −0.10%(12/14) · 3주째 하락, 2023년 4월 이후 최대
  송파 −0.50(11/23) · −0.57(11/30) · −0.58(12/7) · −0.76(12/14). 단순 합 3주 1.91 ✓
  강남 −0.38 → −0.45 · 서초 −0.23 → −0.27 · 강동 −0.13 · 용산·동작 −0.08 · 하락 구 8 → 10곳
  노원 +0.09 · 경기 +0.07 · 전국 0.00 · 서울 전세 +0.06% 97주 · 매물 1년 전보다 +46.6%(아실)
  대시보드(0.76 → 86%): 0.58 → 65.6 · 0.57 → 64.5 · 0.50 → 56.6
  카드2(0.76 → 100): 0.45 → 59.2 · 0.27 → 35.5 · 0.13 → 17.1 · 0.08 → 10.5
  카드3 하락폭(14 → 100): 한보미도 191㎡ 72→58 = 14 · 압구정 현대 84㎡ 66→52.6 = 13.4 → 95.7 · 잠실엘스 84㎡ 37→31 = 6 → 42.9
     비율 14/72 = 19.4% · 13.4/66 = 20.3% · 6/37 = 16.2% ✓
  30억 × 0.76% = 2,280만원 ✓ · 30억 × 1.91% = 5,730만원 ✓

단정하지 않은 것
  · 바닥·추가 하락 전망 → 쓰지 않음
  · 호가(엘스 28억9천)는 실거래가 아님을 밝힘
  · 장기보유특별공제 축소는 '거론'·'분석' 수준으로만
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-17-seocho-artpalace-result.html"
SLUG, PRE = "2026-12-18-songpa-apt-drop", "sp1218"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 163, "2026-12-18"
PREV_SLUG = "seocho-artpalace-result"
BANNED = ["아트팰리스", "24.5대", "생애최초"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "송파 아파트값 0.76% 하락, 서울 낙폭 두 배로 커졌다"
DESC = ("송파 아파트값이 한 주 만에 0.76% 내려 서울 25개 구 가운데 가장 많이 떨어졌습니다. 서울 전체는 −0.10%로 전주의 두 배, 3년 8개월 만에 가장 큰 낙폭입니다. "
        "잠실엘스·압구정 현대·한보미도 실거래와 주간 지수를 읽을 때 헷갈리는 점을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="송파 −0.76%, 강남 −0.45%, 서초 −0.27%. 서울 −0.10%로 3주째 하락. 전셋값은 97주째 상승.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">송파 −0.76%,<br>서울 낙폭 두 배</h1>
  <p class="sub"><strong>송파 아파트값</strong>이 한 주 만에 0.76% 내려 서울에서 가장 많이 떨어졌습니다. 서울 전체는 −0.10%로 3주째 하락입니다. <span class="mark">다만 주간 지수는 내 집 값이 아닙니다. 실제로 팔린 값을 따로 봐야 합니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/14 기준</div><div class="kw">송파 −0.76%</div>
      <p>서울 25개 구 중 <strong>가장 큰 낙폭</strong>.</p></div>
    <div class="kcard"><div class="hot">서울 매매</div><div class="kw">−0.10%</div>
      <p>전주 −0.05%의 <strong>두 배</strong>.</p></div>
    <div class="kcard"><div class="hot">하락한 구</div><div class="kw">10곳</div>
      <p>전주 <strong>8곳</strong>에서 늘었다.</p></div>
    <div class="kcard"><div class="hot">서울 전세</div><div class="kw">+0.06%</div>
      <p><strong>97주째</strong> 상승.</p></div>
  </div>

  <div class="colchart">
    <h3>송파 아파트값 주간 하락률 (%)</h3>
    <span class="badge">4주째 서울 최대 낙폭권</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:56.6%">−0.50</div><div class="barv" style="--h:56.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:64.5%">−0.57</div><div class="barv" style="--h:64.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:65.6%">−0.58</div><div class="barv" style="--h:65.6%"></div></div>
      <div class="col"><div class="v" style="--h:86%">−0.76</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>11월 23일</span><span>11월 30일</span><span>12월 7일</span><span>12월 14일</span></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향(조사 기준일) 보도 기준입니다. 막대 길이는 하락폭 크기이며 0.76을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 송파 아파트값 −0.76%, 서울 낙폭 두 배"),
    ("02-gu", "송파·강남·서초, 낙폭이 더 커졌다"),
    ("03-deals", "실제로 팔린 값, 최고가보다 6억~14억 아래"),
    ("04-index", "주간 −0.76%는 내 집 값이 아니다"),
    ("05-outer", "노원은 아직 +0.09%, 서울이 둘로 갈렸다"),
    ("06-check", "송파 집 보러 가기 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="송파 아파트값,송파 집값,잠실엘스,서울 아파트값 하락,강남3구 집값,압구정 현대,한보미도맨션,부동산원 주간 동향,서울 전세,노원 아파트">
  <h2>송파 아파트값 0.76% 하락, 서울 낙폭 두 배로 커졌다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 송파 아파트값 −0.76%, 서울 낙폭 두 배"></span>

  <p><strong>3줄 요약</strong><br>송파 아파트값이 12월 둘째 주 한 주 동안 0.76% 내려 서울 25개 구 가운데 가장 많이 떨어졌습니다.<br>서울 전체는 −0.10%로 전주의 두 배이고, 2023년 4월 이후 3년 8개월 만에 가장 큰 낙폭입니다.<br>다만 주간 지수는 표본 단지의 평균 흐름이라 내 집 값과 다르고, 같은 주에 서울 전셋값은 97주째 올랐습니다.</p>

  <p>송파 아파트값이 또 서울에서 가장 많이 내렸습니다. 한국부동산원이 17일 발표한 12월 둘째 주(14일 기준) 주간 아파트가격 동향에서 송파구는 0.76% 떨어졌습니다. 전주 −0.58%보다 낙폭이 0.18%포인트 커졌고, 11월 넷째 주부터 4주 내리 −0.5%를 넘었습니다. 부동산원은 잠실동과 신천동 주요 단지 위주로 내렸다고 설명했습니다.</p>
  <p>서울 전체로는 0.10% 내려 3주째 하락입니다. 11월 마지막 주 −0.01%로 95주 만에 처음 꺾인 뒤 −0.05%, −0.10%로 한 주마다 낙폭이 두 배씩 커졌습니다. 2023년 4월 둘째 주 이후 3년 8개월 만에 가장 큰 폭입니다. 하락한 자치구도 8곳에서 10곳으로 늘었고, 광진구와 중구가 이번 주 하락으로 돌아섰습니다.</p>

  <h3>송파 아파트값, 강남·서초보다 더 빠졌다</h3>
  <div class="chart" data-img="카드뉴스 2번 · 송파·강남·서초, 낙폭이 더 커졌다">
    <h3>12월 둘째 주 구별 하락률 (%)</h3>
    <div class="bar"><label>송파구</label>
      <div class="rail"><div class="fill" style="width:100%">−0.76</div></div></div>
    <div class="bar"><label>강남구</label>
      <div class="rail"><div class="fill gray" style="width:59.2%">−0.45</div></div></div>
    <div class="bar"><label>서초구</label>
      <div class="rail"><div class="fill gray" style="width:35.5%">−0.27</div></div></div>
    <div class="bar"><label>강동구</label>
      <div class="rail"><div class="fill gray" style="width:17.1%"></div><span class="railval">−0.13</span></div></div>
    <div class="bar"><label>용산·동작구</label>
      <div class="rail"><div class="fill gray" style="width:10.5%"></div><span class="railval">−0.08</span></div></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향(2026년 12월 14일 기준) 보도 기준입니다. 막대 길이는 하락폭 크기이며 0.76을 기준으로 맞췄습니다.</p>
  </div>
  <p>강남3구가 모두 낙폭을 키웠습니다. 강남구는 −0.38%에서 −0.45%로, 서초구는 −0.23%에서 −0.27%로 더 내렸습니다. 강남·서초는 19주, 송파는 15주 연속 하락입니다. 그 뒤로 강동구 −0.13%, 용산·동작구 −0.08%가 이어졌습니다. 강남권에서 시작된 하락이 한강 변 마포·용산·성동·광진으로 번지고 있다는 보도가 이어졌습니다.</p>
  <p>송파가 유독 큰 이유로는 잠실의 대단지 구성이 꼽힙니다. 잠실엘스·리센츠·트리지움처럼 수천 가구짜리 단지가 몰려 있어 급매 몇 건만 나와도 표본 가격이 크게 움직입니다. 원인으로는 대출 규제와 보유세 부담, 그리고 장기보유특별공제 축소가 거론되면서 집에 살지 않는 소유자의 매물이 늘었다는 분석이 나옵니다. 아실 집계로 서울 아파트 매매 매물은 1년 전보다 46.6% 많습니다.</p>
  <p>숫자를 생활 단위로 바꾸면 이렇습니다. 30억원짜리 아파트가 지수만큼 움직였다고 치면 한 주에 2,280만원입니다. 송파의 최근 3주 하락률을 단순히 더하면 1.91%이고, 30억이면 약 5,730만원입니다. 다만 이 계산은 지수를 그대로 적용한 가정이고, 실제 단지별 가격은 거래가 있어야 확인됩니다.</p>

  <p>영향을 가장 먼저 받는 사람은 지금 집을 팔고 갈아타려는 1주택자입니다. 내 집도 같이 내렸으니 손해가 상쇄된다고 생각하기 쉽지만, 팔 집이 거래가 안 되면 새 집 잔금 일정이 꼬입니다. 반대로 무주택 실수요자에게는 협상 여지가 생긴 셈인데, 대출 한도가 그대로라 낮아진 가격에도 자기 돈이 얼마나 필요한지는 따로 계산해야 합니다.</p>

  <h3>잠실엘스·압구정 현대, 실제로 팔린 값은</h3>
  <div class="chart" data-img="카드뉴스 3번 · 실제로 팔린 값, 최고가보다 6억~14억 아래">
    <h3>최고가 대비 최근 실거래 하락폭 (억원)</h3>
    <div class="bar"><label>한보미도 191㎡</label>
      <div class="rail"><div class="fill" style="width:100%">−14</div></div></div>
    <div class="bar"><label>압구정 현대 84㎡</label>
      <div class="rail"><div class="fill" style="width:95.7%">−13.4</div></div></div>
    <div class="bar"><label>잠실엘스 84㎡</label>
      <div class="rail"><div class="fill gray" style="width:42.9%">−6</div></div></div>
    <p class="cap">국토교통부 실거래가 공개시스템을 인용한 보도(한국경제·파이낸셜뉴스·헤럴드경제, 2026년 11~12월) 기준입니다. 한보미도 72억→58억(12월 8일), 압구정 현대 66억→52억6,000만원, 잠실엘스 37억→31억(11월 9일). 막대 길이는 14억을 기준으로 맞췄습니다.</p>
  </div>
  <p>지수 말고 실제 거래를 보면 내림폭이 더 뚜렷합니다. 잠실엘스 전용 84㎡는 지난달 9일 31억원에 팔렸습니다. 올해 2월 최고가 37억원보다 6억원, 16.2% 낮습니다. 같은 면적 리센츠도 지난달 28일 31억원에 거래됐습니다. 엘스는 호가 28억9,000만원짜리 매물도 나왔다는 보도가 있지만, 이것은 집주인이 부른 값이지 팔린 값이 아닙니다.</p>
  <p>강남구에서는 대치동 한보미도맨션 1·2차 전용 191㎡가 이달 8일 58억원에 거래됐습니다. 지난해 11월 최고가 72억원보다 14억원, 19.4% 낮습니다. 압구정 현대 전용 84㎡도 5월 최고가 66억원보다 13억4,000만원(20.3%) 낮은 52억6,000만원에 팔렸습니다. 재건축 기대가 큰 대표 단지에서도 최고가와 거리가 크게 벌어졌습니다.</p>

  <p>서초구 대장 단지도 비슷합니다. 파이낸셜뉴스는 12일 58억원까지 거래됐던 반포 래미안퍼스티지가 48억원에 팔리는 등 강남3구 대표 단지들이 최고가보다 10억원 안팎 내려왔다고 보도했습니다. 면적과 계약일이 단지마다 다르므로 여러 단지를 한 줄에 놓고 비교하기보다, 관심 단지의 같은 면적 거래만 따로 모아 보는 편이 정확합니다. 최고가가 언제였는지도 함께 봐야 합니다. 상승기 끝자락의 최고가와 비교하면 내림폭이 실제 체감보다 크게 보일 수 있습니다.</p>

  <h3>주간 −0.76%를 읽을 때 헷갈리는 점</h3>
  <div class="chart" data-img="카드뉴스 4번 · 주간 −0.76%는 내 집 값이 아니다">
    <h3>숫자마다 뜻이 다르다</h3>
    <h4>주간 지수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">−0.76%</span>
      <span class="desc">표본 단지 평균 흐름.</span></div>
    <h4>실거래가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">31억</span>
      <span class="desc">실제로 계약된 값.</span></div>
    <h4>호가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">28.9억</span>
      <span class="desc">집주인이 부른 값.</span></div>
    <p class="cap">주간 지수는 한국부동산원, 실거래가와 호가는 잠실엘스 84㎡ 보도(2026년 11~12월) 기준입니다.</p>
  </div>
  <p>이번 주 숫자에서 가장 흔한 오해는 "송파 아파트가 다 0.76% 내렸다"는 읽기입니다. 부동산원 주간 지수는 표본 단지의 시세를 조사해 평균 흐름을 낸 값입니다. 같은 송파에서도 잠실 대단지는 더 내렸을 수 있고, 거래가 없는 단지는 거의 안 움직였을 수 있습니다. 내 단지 값은 국토교통부 실거래가 공개시스템에서 같은 면적의 최근 거래로 따로 봐야 합니다.</p>
  <p>두 번째는 실거래 신고 시차입니다. 아파트 매매는 계약 뒤 30일 안에 신고하면 되므로, 오늘 보이는 거래는 한 달쯤 전 계약일 수 있습니다. 그 사이 호가가 더 내려갔을 수도, 다시 올랐을 수도 있습니다. 급매 한 건이 최고가와 비교되면서 하락폭이 커 보이기도 하니, 같은 면적·같은 층대 거래를 서너 건 묶어 보는 편이 안전합니다.</p>
  <p>지수가 거래보다 먼저 움직이는 경우도 있습니다. 거래가 적은 주에는 실거래만으로 시세를 매기기 어려워 중개업소 시세 같은 자료를 함께 참고합니다. 그래서 매물이 쌓이고 호가가 내려가는 요즘 같은 때는 지수 하락이 실거래보다 앞서 나타나기도 합니다. 지수와 내 단지 실거래가 같은 주에 맞아떨어지지 않는다고 어느 한쪽이 틀린 것은 아닙니다.</p>
  <p>세 번째는 이 숫자가 앞으로의 방향을 말해 주지 않는다는 점입니다. 낙폭이 커졌다는 사실과 바닥이 어디냐는 질문은 다른 문제입니다. 이번 글에서도 전망은 넣지 않았습니다.</p>

  <h3>서울 외곽은 아직 오른다, 노원 +0.09%</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 노원은 아직 +0.09%, 서울이 둘로 갈렸다"></span>
  <p>같은 주 서울에서 가장 많이 오른 곳은 노원구로 0.09% 올랐습니다. 다만 전주보다 오름폭은 절반 아래로 줄었습니다. 경기도는 0.07% 올랐고, 전국은 보합(0.00%)으로 돌아섰습니다. 강남권이 내리고 외곽 중저가 지역이 버티는 모양이 몇 주째 이어지고 있습니다.</p>
  <p>전세는 반대입니다. 서울 아파트 전셋값은 0.06% 올라 97주 연속 상승했습니다. 오름폭은 줄었지만 매매가가 내리는 동안 전세가가 오르면서, 집을 사려던 사람이 전세에 머무는 흐름이 계속되고 있습니다. 세입자라면 매매가 하락을 전셋값 하락으로 읽지 않는 것이 중요합니다. 갱신을 앞뒀다면 같은 단지 최근 전세 거래부터 확인해 두는 편이 낫습니다.</p>

  <p>지난해와 비교하면 차이가 더 분명합니다. 이번 하락은 서울 전체가 같이 빠지는 모양이 아니라 강남3구와 한강 변 고가 단지가 먼저 빠지는 모양입니다. 송파 한 구의 한 주 낙폭 0.76%는 서울 평균 0.10%의 7배가 넘습니다. 그래서 "서울 집값이 떨어진다"는 한 문장만 보고 외곽 단지 매수나 매도를 서두르면 실제 동네 흐름과 어긋날 수 있습니다. 노원·도봉처럼 아직 오르는 구는 그 구의 최근 실거래부터 따로 보는 것이 맞습니다.</p>

  <h3>송파 아파트값 보러 가기 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 송파 집 보러 가기 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="sp1218-06-check.png" src="../images/cards/report/sp1218-06-check.png" alt="체크포인트 카드 · 1. 실거래가, 2. 신고 날짜, 3. 전세 시세" loading="lazy" width="1080" height="1080">
    <figcaption>집 보러 가기 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>실거래가</strong>. 지수 대신 같은 면적의 최근 거래 서너 건을 봅니다.</li>
    <li><strong>신고 날짜</strong>. 계약일과 신고일이 최대 30일 벌어질 수 있습니다.</li>
    <li><strong>전세 시세</strong>. 매매가 내려도 전셋값은 97주째 오르고 있습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>송파 아파트값</strong>은 12월 둘째 주 0.76% 내려 서울에서 가장 많이 떨어졌고, 서울 전체도 −0.10%로 3년 8개월 만에 가장 큰 폭으로 내렸습니다. 잠실엘스 84㎡는 최고가보다 6억원, 압구정 현대 84㎡는 13억4,000만원 낮게 팔렸습니다. <span class="mark">다만 주간 지수는 평균 흐름이고 호가는 팔린 값이 아니므로, 내 단지는 실거래가 공개시스템에서 같은 면적 거래로 따로 확인해야 합니다.</span> 다음 주간 동향은 다음 주에 나옵니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 주간 변동률은 한국부동산원 발표 보도 기준이고, 단지별 거래가는 국토교통부 실거래가 공개시스템을 인용한 언론 보도 기준입니다. 금액 환산은 지수를 그대로 적용한 가정입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 한국부동산원 12월 둘째 주 주간 아파트가격 동향 보도(2026-12-17, 헤럴드경제·파이낸셜뉴스·서울경제·아시아경제) · 한국경제 한보미도·압구정 현대 실거래 보도(2026-12-17) · 헤럴드경제·파이낸셜뉴스 잠실엘스·리센츠 보도(2026-11) · 아실 매물 집계 · 국토교통부 실거래가 공개시스템<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''
KW = "송파 아파트값"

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
