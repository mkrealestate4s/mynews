# -*- coding: utf-8 -*-
"""리포트 #149 (2026-12-05 토) 여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의. #148 포스트에 얹었다.

메인 검색어: 여의도 재건축
요일 종류: 토요일 구 단위 동네 리포트(일정형). 영등포 여의도 12월 달력.
핫이슈 훑기: 새 건 없음. 청량리 롯데캐슬 하이루체 줍줍 4만4,669명은 결과 기사(#148 때 제외), 반포124 재심의(12/4) 결과 보도는 아직 검색 안 됨.

수치와 검산
  사건일과 오늘의 간격: 삼익 전체회의 12/5 → 0일(오늘) · 은하 12/6 → 1일 · 진주 유찰 11/30 → 5일.
  삼익 12/5 · 은하 12/6 토지등소유자 전체회의 (파이낸셜뉴스 11/30, 대한경제 12/3)
  사업시행자(신탁): 삼익 한국토지신탁 · 은하 하나자산신탁
  예정 공사비: 은하 약 5,373억 · 삼익 약 5,280억 → 합 1조653억 (5,373+5,280=10,653)
  3.3㎡당 1,050만원(두 단지, 9~10월 보도) · 진주 1,260만원 → 차이 210만원 (20%)
  계획: 삼익 최고 56층 630가구 · 은하 최고 49층 672가구(서울시 수정가결 보도, 650여 가구로 쓴 보도도 있음)
  삼익 가구당 공사비: 5,280억 ÷ 630 = 약 8억3,800만원
  대시보드 세로 (1,260 → 86): 1,050 → 71.7
  카드3 가로 (5,373 → 100): 5,280 → 98.3
  여의도 17곳 중 10곳 시공사 확정·절차 중(확정 7 · 진행 3) (파이낸셜뉴스 11/30)
  진주: 11/30 입찰 마감 DL이앤씨 단독 → 유찰, 2차 공고 예정 · 380 → 602가구 최고 57층 · 당초 1월 말 총회 목표
  GS 조건(대한경제 12/3 단독): 분담금 입주 후 최대 4년 유예 · 입찰보증금 CD+0%

단정하지 않은 것
  · 회의 결과(가결 여부): 오늘·내일 회의라 아직 없다 · GS 조건: 한 매체 단독 보도
  · 은하 가구 수: 보도마다 다름 · 진주 2차 공고일: 미정
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-04-seoul-95weeks.html"
SLUG, PRE = "2026-12-05-yeouido-samik", "ysg1205"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 149, "2026-12-05"
PREV_SLUG = "seoul-95weeks"
BANNED = ["95주", "송파 −0.57"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의"
DESC = ("여의도 삼익아파트가 12월 5일, 은하아파트가 6일 시공사 선정을 위한 토지등소유자 전체회의를 엽니다. "
        "두 단지 예정 공사비는 합쳐 1조653억원이고 두 번 모두 GS건설만 입찰에 왔습니다. 진주아파트 유찰까지 여의도 12월 일정을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="여의도 삼익 12월 5일, 은하 6일 시공사 선정 전체회의. 공사비 합계 1조653억원, 두 번 다 GS건설 단독. 진주아파트는 11월 30일 DL이앤씨 단독으로 유찰.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">삼익은 오늘,<br>은하는 내일</h1>
  <p class="sub"><strong>여의도 재건축</strong> 쌍둥이 단지 삼익·은하아파트가 이번 주말 시공사 선정 회의를 엽니다. 두 단지 예정 공사비는 합쳐 <strong>1조653억원</strong>입니다. <span class="mark">두 번의 입찰에 모두 GS건설 한 곳만 왔습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 오늘</div><div class="kw">삼익 12/5</div>
      <p>시공사 선정 <strong>전체회의</strong>.</p></div>
    <div class="kcard"><div class="hot">내일</div><div class="kw">은하 12/6</div>
      <p>같은 <strong>GS건설 단독</strong>.</p></div>
    <div class="kcard"><div class="hot">두 단지 공사비</div><div class="kw">1조653억</div>
      <p>은하 5,373억 · <strong>삼익 5,280억</strong>.</p></div>
    <div class="kcard"><div class="hot">11/30 마감</div><div class="kw">진주 유찰</div>
      <p>DL이앤씨 <strong>혼자 왔다</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>여의도 재건축 3.3㎡당 예정 공사비 (만원)</h3>
    <span class="badge">진주가 210만원 더 높다</span>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:86%">1,260</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:71.7%">1,050</div><div class="barv" style="--h:71.7%"></div></div>
      <div class="col dim"><div class="v" style="--h:71.7%">1,050</div><div class="barv" style="--h:71.7%"></div></div>
    </div>
    <div class="collbl"><span>진주</span><span>삼익</span><span>은하</span></div>
    <p class="cap">각 사업장 입찰공고 보도(2026년 9~11월) 기준입니다. 막대 길이는 최댓값 1,260만원을 기준으로 맞췄습니다. 공사 조건이 달라 높고 낮음을 사업성 차이로 바로 읽지는 않습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의"),
    ("02-dates", "여의도 재건축 12월 달력"),
    ("03-cost", "두 단지 공사비 1조653억원"),
    ("04-map", "여의도 17곳 중 10곳이 시공사 가시권"),
    ("05-jinju", "진주아파트, DL이앤씨 혼자 왔다"),
    ("06-check", "여의도 집 보러 가기 전 3가지"),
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

ARTICLE = '''<article data-tags="여의도 재건축,여의도삼익아파트,여의도은하아파트,GS건설,여의도진주아파트,DL이앤씨,영등포재건축,시공사선정,신탁방식재건축,여의도시범아파트">
  <h2>여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의"></span>

  <p><strong>3줄 요약</strong><br>여의도 삼익아파트가 12월 5일, 은하아파트가 12월 6일 시공사 선정을 위한 토지등소유자 전체회의를 엽니다.<br>두 단지 예정 공사비는 합쳐 1조653억원이고, 두 번의 입찰에 모두 GS건설 한 곳만 왔습니다.<br>같은 여의도 진주아파트는 11월 30일 입찰에 DL이앤씨만 와서 유찰돼 2차 공고를 준비합니다.</p>

  <p>여의도 재건축 쌍둥이 단지가 이번 주말 시공사를 정합니다. 파이낸셜뉴스와 대한경제 보도에 따르면 삼익아파트는 12월 5일, 은하아파트는 12월 6일 각각 토지등소유자 전체회의를 열어 시공사 선정 안건을 다룹니다. <span class="mark">두 단지 모두 두 차례 입찰에 GS건설 한 곳만 참여했습니다.</span> 경쟁 입찰이 두 번 성립하지 않으면 수의계약으로 시공사를 정할 수 있어, 이번 회의가 사실상 GS건설 선정 여부를 묻는 자리입니다.</p>
  <p>조합 총회가 아니라 전체회의라는 이름이 붙은 이유는 사업 방식에 있습니다. 두 단지는 신탁사가 사업시행자를 맡는 신탁 방식으로 재건축을 진행합니다. 삼익은 한국토지신탁, 은하는 하나자산신탁입니다. 신탁 방식에서는 조합 대신 신탁사가 사업을 끌고 가고, 중요한 결정은 토지등소유자 전체회의에서 의결합니다.</p>
  <p>신탁 방식은 조합을 만들고 임원을 뽑는 과정을 건너뛸 수 있어 초기 속도가 빠른 대신, 신탁사에 수수료를 내야 합니다. 여의도에서는 이 방식을 고른 단지가 여럿입니다. 11월에 시공사를 정한 시범아파트도 한국자산신탁이 사업시행자를 맡았습니다. 소유주 입장에서는 회의 안건과 자료를 신탁사가 내놓는다는 점만 다를 뿐, 표결권은 조합 방식과 마찬가지로 각자에게 있습니다.</p>

  <h3>여의도 재건축 12월 달력: 5일 삼익, 6일 은하</h3>
  <div class="chart" data-img="카드뉴스 2번 · 여의도 재건축 12월 달력">
    <h3>여의도 재건축 12월 달력</h3>
    <h4>삼익아파트 토지등소유자 전체회의</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">12월 5일</span>
      <span class="desc">시공사 선정 안건, 오늘.</span></div>
    <h4>은하아파트 토지등소유자 전체회의</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 6일</span>
      <span class="desc">같은 GS건설 단독, 내일.</span></div>
    <h4>진주아파트 시공사 2차 입찰</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">미정</span>
      <span class="desc">11월 30일 1차는 유찰.</span></div>
    <p class="cap">파이낸셜뉴스(11월 30일)·대한경제(12월 3일) 보도 기준입니다. 회의 결과와 진주아파트 2차 공고일은 사업시행자·조합 공지로 확인하십시오.</p>
  </div>
  <p>결론부터 말하면 이번 주말 두 회의가 끝나면 여의도 서쪽 끝 두 단지의 시공사가 한꺼번에 정해질 가능성이 큽니다. 두 단지는 길 하나를 사이에 둔 이웃 단지입니다. 사업시행자는 다르지만 한 건설사가 두 곳을 같이 맡는 방안이 일찍부터 거론됐고, 보도에 따르면 주민 설문에서도 양쪽 소유주 90% 이상이 통합 시공에 찬성했습니다.</p>
  <p>날짜를 하루씩 떨어뜨린 것도 그래서 눈여겨볼 대목입니다. 삼익이 먼저 결정을 내리면 은하는 그 결과를 보고 다음 날 표결합니다. 한쪽이 부결되면 통합 시공 구상 전체가 흔들릴 수 있습니다. 결과는 회의 당일 저녁이나 다음 날 보도로 나오는 경우가 많습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 전체회의에서 시공사가 정해져도 바로 공사가 시작되는 건 아닙니다. 시공사 선정 뒤에는 공사 계약, 사업시행계획인가, 관리처분계획인가, 이주와 철거가 차례로 남아 있습니다. 서울 재건축에서 시공사 선정부터 착공까지는 보통 몇 년이 걸립니다.</p>
  <p>수의계약이면 건설사가 내건 조건을 그대로 받아야 한다고 생각하기 쉽지만 그렇지는 않습니다. 시공사로 정해진 뒤에도 공사비, 마감재, 공사 기간은 본계약 전까지 협상 대상입니다. 경쟁 상대가 없었던 만큼 소유주들이 계약서에 무엇이 들어가는지를 더 꼼꼼히 봐야 하는 이유이기도 합니다.</p>

  <h3>삼익·은하 예정 공사비, 합쳐 1조653억원</h3>
  <div class="chart" data-img="카드뉴스 3번 · 두 단지 공사비 1조653억원">
    <h3>여의도 삼익·은하 예정 공사비 (억원)</h3>
    <div class="bar"><label>은하</label>
      <div class="rail"><div class="fill" style="width:100%">약 5,373</div></div></div>
    <div class="bar"><label>삼익</label>
      <div class="rail"><div class="fill gray" style="width:98.3%">약 5,280</div></div></div>
    <p class="cap">입찰공고 보도 기준 예정 공사비입니다. 막대 길이는 최댓값 5,373억원을 기준으로 맞췄습니다. 계약 단계에서 바뀔 수 있습니다.</p>
  </div>
  <p>두 단지 예정 공사비는 은하 약 5,373억원, 삼익 약 5,280억원으로 합치면 1조653억원입니다. 3.3㎡당으로는 두 단지 모두 1,050만원으로 공고됐습니다. 정비계획상 삼익은 최고 56층 630가구, 은하는 최고 49층 672가구로 다시 짓는 안입니다. 은하는 650여 가구로 쓴 보도도 있어 가구 수는 심의 단계에서 다시 바뀔 수 있습니다.</p>
  <p>숫자로 감을 잡아 보겠습니다. 삼익 공사비 5,280억원을 계획 630가구로 나누면 가구당 약 8억3,800만원입니다. 이 돈을 소유주가 전부 내는 것은 아닙니다. 일반분양 수입과 각자 가진 집의 감정평가액에 따라 분담금이 달라지고, 그 숫자는 관리처분 단계에서야 나옵니다. 지금 단계의 공사비는 사업 규모를 가늠하는 기준으로만 보면 됩니다.</p>
  <p>입찰 조건도 관심거리입니다. 대한경제는 GS건설이 두 단지에 분담금 납부를 입주 후 최대 4년까지 미뤄 주고, 입찰보증금을 CD금리 수준으로 빌려주는 조건을 냈다고 단독 보도했습니다. 한 매체 보도라 실제 계약서에 같은 조건이 들어가는지는 전체회의 자료와 이후 계약 내용으로 확인해야 합니다. 분담금 유예는 목돈이 없는 고령 소유주에게 특히 큰 조건입니다.</p>

  <h3>여의도 재건축 17곳 중 10곳, 시공사 가시권</h3>
  <div class="chart" data-img="카드뉴스 4번 · 여의도 17곳 중 10곳이 시공사 가시권">
    <h3>여의도 재건축 시공사 선정 현황</h3>
    <h4>여의도 재건축 사업장</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">17곳</span>
      <span class="desc">아파트지구 재건축 전체.</span></div>
    <h4>시공사 확정</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">7곳</span>
      <span class="desc">시범·대교 등은 삼성물산.</span></div>
    <h4>선정 절차 진행</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3곳</span>
      <span class="desc">삼익·은하·진주가 여기.</span></div>
    <p class="cap">파이낸셜뉴스(2026년 11월 30일) 집계 기준입니다. 확정 사업장 목록은 매체마다 묶는 방식이 달라 단지별로는 정비사업 정보몽땅에서 확인하십시오.</p>
  </div>
  <p>여의도 전체로 보면 판이 거의 짜였습니다. 파이낸셜뉴스는 여의도 재건축 사업장 17곳 가운데 10곳이 시공사를 확정했거나 선정 절차를 밟고 있다고 정리했습니다. 확정 7곳, 진행 3곳입니다. 가장 큰 시범아파트는 11월 16일 전체회의에서 삼성물산을 시공사로 최종 선정했고, 대교아파트도 삼성물산이 맡았습니다.</p>
  <p>눈에 띄는 건 경쟁이 거의 없었다는 점입니다. 시범, 목화, 삼익, 은하, 진주까지 첫 입찰에 건설사가 한 곳씩만 온 곳이 줄을 이었습니다. 건설사들이 공사비와 사업성을 따져 이길 수 있는 곳만 골라 들어가는 선별 수주가 굳어진 탓으로 보도들은 풀이합니다. 경쟁이 없으면 조합은 조건을 끌어올릴 지렛대가 약해집니다. 시범아파트도 두 번째 현장설명회까지 삼성물산만 와서 수의계약으로 넘어간 뒤 11월 전체회의에서 선정됐습니다. 삼익·은하가 지금 같은 길을 밟고 있는 셈입니다.</p>
  <p>누가 영향을 받는지 보면 여의도 소유주와 매수 대기자 모두입니다. 시공사가 정해진 단지는 다음 단계 일정이 잡히면서 사업 속도에 대한 불확실성이 줄어듭니다. 반대로 유찰이 반복되는 단지는 일정이 몇 달씩 밀립니다. 같은 여의도 안에서도 단지마다 속도 차이가 벌어지고 있다는 뜻입니다.</p>

  <h3>11월 30일 진주아파트, DL이앤씨 혼자 와서 유찰</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 진주아파트, DL이앤씨 혼자 왔다"></span>
  <p>여의도 진주아파트는 11월 30일 시공사 입찰을 마감했지만 DL이앤씨 한 곳만 참여해 유찰됐습니다. 조합은 빠른 시일 안에 2차 입찰 공고를 내겠다고 밝혔습니다. 2차에서도 DL이앤씨만 오면 삼익·은하처럼 수의계약으로 갈 수 있습니다. 조합은 당초 내년 1월 말 시공사 선정 총회를 목표로 잡았습니다.</p>
  <p>진주아파트는 지금 380가구를 최고 57층 602가구로 다시 짓는 계획입니다. 예정 공사비는 3.3㎡당 1,260만원으로 삼익·은하 1,050만원보다 210만원, 비율로 20% 높습니다. 층수가 높고 가구 수가 적은 고층 설계일수록 단위 공사비가 올라가는 경향이 있어, 두 숫자를 단순히 비싸다 싸다로 비교하기는 어렵습니다.</p>
  <p>다음에 열릴 날짜는 진주아파트 2차 입찰 공고입니다. 공고일이 나오면 현장설명회와 입찰 마감까지 보통 한 달 남짓 걸립니다. 1월 말 총회 목표를 지키려면 12월 안에 공고가 나와야 하는 셈이라, 이달 조합 공지를 눈여겨볼 만합니다.</p>

  <h3>여의도 재건축 단지 보러 가기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 여의도 집 보러 가기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="ysg1205-06-check.png" src="../images/cards/report/ysg1205-06-check.png" alt="체크포인트 카드 · 1. 회의 결과, 2. 거래 제한, 3. 계획 가구 수" loading="lazy" width="1080" height="1080">
    <figcaption>여의도 재건축 단지를 보기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>회의 결과</strong>. 12월 5일 삼익, 6일 은하 전체회의 결과는 신탁사 공지와 보도로 확인하십시오. 가결 전까지는 선정이 아닙니다.</li>
    <li><strong>거래 제한</strong>. 재건축 단지의 매수자 지위 승계·거래 제한은 단계마다 다릅니다. 신탁사·영등포구청·정비사업 정보몽땅(cleanup.seoul.go.kr)에서 확인하십시오.</li>
    <li><strong>계획 가구 수</strong>. 630가구·672가구·602가구는 심의 단계마다 바뀔 수 있는 계획치입니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>여의도 재건축</strong> 삼익아파트는 12월 5일, 은하아파트는 6일 시공사 선정 전체회의를 엽니다. 두 단지 예정 공사비는 합쳐 1조653억원이고 두 번의 입찰에 GS건설 한 곳만 왔습니다. <span class="mark">진주아파트는 11월 30일 DL이앤씨 단독으로 유찰돼 2차 공고를 준비합니다.</span> 여의도 17곳 중 10곳이 시공사 가시권에 들어온 만큼, 남은 단지의 입찰 공고가 다음 일정입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 전체회의 결과는 회의 뒤 사업시행자 공지로 확정됩니다. 계획 가구 수·층수·공사비는 심의와 계약 단계에서 바뀔 수 있으며, GS건설 입찰 조건은 한 매체 보도 기준입니다. 조합원 지위·거래 제한은 신탁사·구청·정비사업 정보몽땅에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 파이낸셜뉴스 여의도 재건축 시공사 현황(2026-11-30) · 대한경제 삼익·은하 GS건설 입찰 조건(2026-12-03) · 뉴스핌·한국아이닷컴 삼익·은하 현장설명회(2026-09~10) · 진주아파트 입찰 마감 보도(2026-11-30) · 서울시 정비계획 수정가결 보도<br>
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
KW = "여의도 재건축"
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
