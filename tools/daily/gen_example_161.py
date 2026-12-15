# -*- coding: utf-8 -*-
"""리포트 #161 (2026-12-16 수 · 제도 Q&A형) 2027 표준주택·표준지 공시가격(안) 열람 시작. #160 포스트에 얹었다.

메인 검색어: 2027 공시가격
글 종류: 수요일 대출·세금·제도 (Q&A형).
핫이슈 훑기: 청약·줍줍 새 단지 없음(청량리 하이루체 12/3, 잠실 래미안아이파크 11월은 지난 것) → 없음.
정책 공지: 국토교통부 보도자료(2026-12-15) 2027 표준지·표준주택 공시가격(안) 12/16 열람 → 오늘 씀.
  파이낸셜뉴스(12/15)·이코리아·국세신문·뉴스서울 등이 같은 수치 보도.

수치와 검산
  사건일과 오늘의 간격: 보도자료 12/15 → 1일 · 열람 시작 12/16 → 0일.
  2027(안) 전국: 표준지 3.64% · 표준주택 2.83% (2026: 표준지 3.35% · 표준주택 2.51%, 뉴시스 2025-12-17)
  시도 표준주택: 서울 5.45 · 경기 2.59 · 부산 1.76 · 세종 1.48 · 인천 1.36
  시도 표준지: 서울 5.37 · 경기 3.06 · 세종 2.67 · 대전 2.14 · 충북 2.02
  서울 표준주택 2026 4.50 → 2027 5.45 (+0.95%p)
  시세반영률 동결: 표준지 65.5 · 표준주택 53.6 (9억 미만 52.4 · 9~15억 53.5 · 15억 이상 58.4) · 공동주택 69.0
  열람·의견 12/16~2027-01-04 · 공시 2027-01-22 (관보)
  대시보드 세로 (3.64 → 86%): 2.51 → 59.3 · 2.83 → 66.9 · 3.35 → 79.1
  카드3 가로 (5.45 → 100): 2.83 → 51.9 · 2.59 → 47.5 · 1.76 → 32.3 · 1.36 → 25.0
  예시 공시가 5억: 서울 ×5.45% = 2,725만 · 전국 ×2.83% = 1,415만 · 경기 ×2.59% = 1,295만 · 부산 ×1.76% = 880만
    카드5 가로 (2,725 → 100): 1,415 → 51.9 · 1,295 → 47.5 · 880 → 32.3
  시세 10억 단독주택 × 53.5% = 5억3,500만 (가격대 9~15억 반영률)

단정하지 않은 것
  · 수치는 '안'이며 의견청취·심의 뒤 1/22 확정
  · 구별 2027 상승률은 보도에서 못 찾음 → 쓰지 않음 (2026 구별은 참고로만)
  · 보유세 금액은 계산하지 않음 (공제·세율·비율이 사람마다 다름)
  · 아파트(공동주택) 공시가격은 이번 발표가 아님
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-15-mokdong8-sinwol-daewoo.html"
SLUG, PRE = "2026-12-16-gongsi-2027-standard", "gsp1216"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 161, "2026-12-16"
PREV_SLUG = "mokdong8-sinwol-daewoo"
BANNED = ["목동8단지", "신월시영", "1,054"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "2027 공시가격 열람 시작, 서울 단독주택 5.45% 올라"
DESC = ("2027 공시가격(안) 열람이 12월 16일 시작됐습니다. 전국 표준주택 2.83%, 표준지 3.64% 오르고 서울은 단독주택 5.45%로 가장 많이 올랐습니다. "
        "시도별 상승률, 열람·의견제출 방법, 내 집이면 얼마 오르는지 예시를 질문 5개로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="표준주택 2.83%·표준지 3.64% 상승, 서울 단독주택 5.45%. 열람·의견제출은 1월 4일까지, 확정 공시는 1월 22일.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">2027 공시가격,<br>오늘부터 열람</h1>
  <p class="sub"><strong>2027 공시가격</strong>(안) 가운데 표준주택과 표준지 가격이 12월 16일부터 공개됩니다. 전국 표준주택은 2.83%, 서울은 5.45% 올랐습니다. <span class="mark">의견제출은 1월 4일까지, 확정 공시는 1월 22일입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/16 열람</div><div class="kw">2.83%</div>
      <p>전국 <strong>표준주택</strong> 상승률.</p></div>
    <div class="kcard"><div class="hot">전국 표준지</div><div class="kw">3.64%</div>
      <p>땅값 공시지가 <strong>상승률</strong>.</p></div>
    <div class="kcard"><div class="hot">서울 표준주택</div><div class="kw">5.45%</div>
      <p>시도 가운데 <strong>가장 높음</strong>.</p></div>
    <div class="kcard"><div class="hot">의견제출 마감</div><div class="kw">1월 4일</div>
      <p>확정 공시는 <strong>1월 22일</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>전국 공시가격 상승률, 작년과 올해 (%)</h3>
    <span class="badge">둘 다 작년보다 높다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:59.3%">2.51</div><div class="barv" style="--h:59.3%"></div></div>
      <div class="col"><div class="v" style="--h:66.9%">2.83</div><div class="barv" style="--h:66.9%"></div></div>
      <div class="col dim"><div class="v" style="--h:79.1%">3.35</div><div class="barv" style="--h:79.1%"></div></div>
      <div class="col"><div class="v" style="--h:86%">3.64</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>2026 주택</span><span>2027 주택</span><span>2026 토지</span><span>2027 토지</span></div>
    <p class="cap">주택은 표준단독주택, 토지는 표준지 기준입니다. 2027년은 국토교통부 보도자료(2026년 12월 15일)의 '안', 2026년은 작년 12월 발표 기준입니다. 막대 길이는 3.64%를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 2027 공시가격 열람 시작"),
    ("02-rise", "전국 표준주택 2.83%, 표준지 3.64%"),
    ("03-region", "시도별 표준주택, 서울 5.45%"),
    ("04-date", "열람·의견제출 1월 4일까지"),
    ("05-example", "공시가 5억 집이면 얼마 오르나"),
    ("06-check", "2027 공시가격, 지금 확인할 3가지"),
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

ARTICLE = '''<article data-tags="2027 공시가격,공시가격 열람,표준주택 공시가격,표준지 공시지가,단독주택 공시가격,공시가격알리미,공시가격 이의신청,보유세,재산세,시세반영률">
  <h2>2027 공시가격 열람 시작, 서울 단독주택 5.45% 올라</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 2027 공시가격 열람 시작"></span>

  <p><strong>3줄 요약</strong><br>2027 공시가격(안) 가운데 표준주택과 표준지 가격이 12월 16일부터 공개됩니다.<br>전국 표준주택은 2.83%, 표준지는 3.64% 올랐고 서울은 단독주택 5.45%, 토지 5.37%로 시도 가운데 가장 많이 올랐습니다.<br>내 집 가격에 의견이 있으면 1월 4일까지 내야 하고, 확정 공시는 1월 22일입니다.</p>

  <p>2027 공시가격 열람이 오늘 시작됐습니다. 국토교통부는 15일 2027년 표준지 공시지가(안)와 표준주택 공시가격(안)을 발표하고 16일부터 2027년 1월 4일까지 소유자 열람과 의견청취를 받는다고 밝혔습니다. 열람은 부동산 공시가격알리미와 해당 시·군·구청 민원실에서 할 수 있습니다.</p>
  <p>이번에 나온 것은 전국에서 뽑은 표준 단독주택과 표준 토지의 가격입니다. 내 집 가격이 바로 나온 것은 아니지만, 구청이 매기는 개별 단독주택 가격과 개별 땅값이 이 표준 가격을 기준으로 정해집니다. 그래서 단독주택이나 땅을 가진 사람에게는 내년 세금의 첫 신호입니다.</p>

  <h3>2027 공시가격, 얼마나 올랐어요?</h3>
  <span class="imgslot" hidden data-img="카드뉴스 2번 · 전국 표준주택 2.83%, 표준지 3.64%"></span>
  <p>전국 표준주택은 2.83%, 표준지는 3.64% 올랐습니다. 둘 다 작년보다 오름폭이 커졌습니다. 2026년 발표 때는 표준주택 2.51%, 표준지 3.35%였으니 주택은 0.32%p, 토지는 0.29%p 더 오른 셈입니다.</p>
  <p>오름폭이 커진 이유는 시세입니다. 정부는 시세 대비 공시가격 비율인 시세반영률을 올해와 같은 수준으로 묶었습니다. 비율을 그대로 두었는데 공시가격이 올랐다면, 그만큼 기준 시점의 시세가 올랐다는 뜻입니다. 올해 서울 집값이 하반기까지 오르다 12월 들어 하락으로 돌아섰지만, 공시가격은 1월 1일 시세를 기준으로 하므로 연말 흐름은 거의 반영되지 않습니다.</p>
  <p>누가 영향을 받는가 하면 단독주택·다가구주택 소유자와 토지 소유자입니다. 아파트·연립·다세대 같은 공동주택은 이번 발표 대상이 아닙니다. 이 부분은 아래 다섯 번째 질문에서 따로 정리했습니다.</p>

  <h3>서울 단독주택 공시가격은 왜 5%대예요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 시도별 표준주택, 서울 5.45%">
    <h3>시도별 표준주택 상승률 (%)</h3>
    <div class="bar"><label>서울</label>
      <div class="rail"><div class="fill" style="width:100%">5.45</div></div></div>
    <div class="bar"><label>전국</label>
      <div class="rail"><div class="fill gray" style="width:51.9%">2.83</div></div></div>
    <div class="bar"><label>경기</label>
      <div class="rail"><div class="fill gray" style="width:47.5%">2.59</div></div></div>
    <div class="bar"><label>부산</label>
      <div class="rail"><div class="fill gray" style="width:32.3%">1.76</div></div></div>
    <div class="bar"><label>인천</label>
      <div class="rail"><div class="fill gray" style="width:25%">1.36</div></div></div>
    <p class="cap">국토교통부 2027년 표준주택 공시가격(안) 기준입니다. 막대 길이는 서울 5.45%를 기준으로 맞췄습니다.</p>
  </div>
  <p>서울이 5.45%로 시도 가운데 가장 많이 올랐습니다. 경기 2.59%, 부산 1.76%, 세종 1.48%, 인천 1.36%가 뒤를 이었습니다. 서울은 전국 평균의 두 배 가까이 됩니다. 작년 서울 표준주택 상승률이 4.50%였으니 1년 새 0.95%p 더 커졌습니다.</p>
  <p>땅값도 같은 그림입니다. 표준지 상승률은 서울 5.37%, 경기 3.06%, 세종 2.67%, 대전 2.14%, 충북 2.02% 순이었습니다. 서울은 주택과 토지 모두 5%대로 올라섰고 나머지 지역은 대부분 3% 아래입니다. 서울 안에서도 고가 단독주택이 많은 동네가 더 올랐을 가능성이 크지만, 2027년 자치구별 숫자는 아직 보도되지 않았습니다. 참고로 작년 발표에서는 용산구 6.78%, 성동구 6.22%, 강남구 5.83%가 서울 상위였습니다.</p>
  <p>서울 표준주택 상승률이 표준지보다 조금 높은 점도 눈여겨볼 만합니다. 단독주택 가격은 땅과 건물을 합쳐 매기는데, 건물은 해마다 낡아 값이 깎이므로 보통 주택 상승률이 땅값 상승률보다 낮게 나옵니다. 전국은 주택 2.83%, 토지 3.64%로 그 순서였습니다. 서울만 주택 5.45%가 토지 5.37%보다 높아, 단독주택 자체를 찾는 수요가 땅값 이상으로 붙었다는 해석도 가능합니다.</p>
  <p>지방 소유자라면 오름폭이 1%대라 세금 변화가 크지 않을 수 있습니다. 반대로 서울에서 단독주택이나 상가 땅을 가진 사람은 이번 열람 숫자를 한 번 확인해 둘 만합니다.</p>

  <h3>2027 공시가격 열람, 어디서 언제까지 해요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 열람·의견제출 1월 4일까지">
    <h3>2027 표준 공시가격 일정</h3>
    <h4>열람 시작</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 16일</span>
      <span class="desc">공시가격알리미·구청 민원실.</span></div>
    <h4>의견제출 마감</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월 4일</span>
      <span class="desc">소유자 의견청취 끝.</span></div>
    <h4>확정 공시</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월 22일</span>
      <span class="desc">심의 뒤 관보 공시.</span></div>
    <p class="cap">국토교통부 보도자료(2026년 12월 15일) 기준입니다. 개별 주택·토지 가격은 이후 시·군·구가 따로 공시합니다.</p>
  </div>
  <p>열람은 부동산 공시가격알리미 누리집에서 주소로 검색하면 됩니다. 인터넷이 어렵다면 집이나 땅이 있는 시·군·구청 민원실에서도 볼 수 있습니다. 가격이 시세와 맞지 않는다고 생각하면 같은 곳에서 의견서를 낼 수 있고, 마감은 1월 4일입니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 내 집이 표준주택이 아니면 공시가격알리미에서 내 주소가 바로 나오지 않을 수 있습니다. 표준주택은 전국 단독주택 가운데 대표로 뽑은 집이고, 나머지 집의 개별 가격은 봄에 구청이 따로 공시합니다. 그때 다시 열람과 이의신청 기회가 있으므로 지금 내 주소가 안 보인다고 놓친 것은 아닙니다.</p>
  <p>의견을 낼 때는 근거가 있어야 받아들여질 가능성이 큽니다. 주변 비슷한 집의 실제 거래가, 감정평가서, 집 상태처럼 숫자로 보일 수 있는 자료를 함께 내는 것이 일반적입니다. 접수된 의견은 재조사와 중앙부동산가격공시위원회 심의를 거쳐 1월 22일 확정 가격에 반영 여부가 정해집니다.</p>

  <h3>공시가 5억 단독주택이면 얼마나 올라요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 공시가 5억 집이면 얼마 오르나">
    <h3>공시가 5억원 집에 상승률을 그대로 적용하면</h3>
    <div class="bar"><label>서울 5.45%</label>
      <div class="rail"><div class="fill" style="width:100%">+2,725만</div></div></div>
    <div class="bar"><label>전국 2.83%</label>
      <div class="rail"><div class="fill gray" style="width:51.9%">+1,415만</div></div></div>
    <div class="bar"><label>경기 2.59%</label>
      <div class="rail"><div class="fill gray" style="width:47.5%">+1,295만</div></div></div>
    <div class="bar"><label>부산 1.76%</label>
      <div class="rail"><div class="fill gray" style="width:32.3%">+880만</div></div></div>
    <p class="cap">평균 상승률을 단순 적용한 예시 계산입니다. 실제 내 집 가격은 개별 공시가격으로 따로 정해집니다. 막대 길이는 2,725만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>평균 상승률을 그대로 넣어 보면 공시가 5억원 단독주택은 서울에서 약 2,725만원, 경기에서 약 1,295만원, 부산에서 약 880만원 오릅니다. 전국 평균 2.83%면 1,415만원입니다. 실제로는 동네와 집마다 오름폭이 달라 이보다 크거나 작을 수 있습니다.</p>
  <p>공시가격과 시세의 관계도 같이 보면 좋습니다. 2027년 표준주택 시세반영률은 53.6%로 동결됐고, 가격대별로는 9억원 미만 52.4%, 9억~15억원 53.5%, 15억원 이상 58.4%입니다. 시세 10억원인 단독주택이라면 공시가격은 대략 5억3,500만원 선이 됩니다. 같은 값의 아파트(공동주택 반영률 69.0%)보다 공시가격이 낮게 잡히는 구조입니다.</p>
  <p>이 계산을 한 번 더 이어 보면, 올해 공시가격이 5억3,500만원인 서울 단독주택에 평균 상승률 5.45%를 적용할 때 내년 공시가격은 약 5억6,400만원, 약 2,900만원 오른 셈입니다. 같은 집이 경기에 있었다면 오름폭은 1,400만원 안팎입니다. 같은 값의 집이라도 지역에 따라 공시가격 오름폭이 두 배 넘게 벌어집니다.</p>
  <p>세금이 얼마나 늘지는 한 줄로 말하기 어렵습니다. 재산세·종부세는 공시가격에 공정시장가액비율을 곱하고 공제와 세율, 세부담 상한을 거쳐 계산되며 1주택 여부에 따라 크게 달라집니다. 공시가격은 건강보험료, 기초연금 같은 여러 제도의 기준으로도 쓰이므로 은퇴 가구라면 세금 말고도 영향이 있는지 함께 살펴볼 만합니다.</p>

  <h3>우리 아파트 공시가격도 이번에 나온 거예요?</h3>
  <p>아닙니다. 이번에 나온 것은 단독주택과 토지의 표준 가격뿐입니다. 아파트·연립·다세대 같은 공동주택 공시가격은 보통 3월 중순에 열람을 시작합니다. 올해(2026년) 공동주택 가격은 3월 18일부터 4월 6일까지 열람과 의견제출을 받았습니다.</p>
  <p>다만 아파트 소유자도 방향은 짐작할 수 있습니다. 공동주택 시세반영률도 69.0%로 동결돼 있어서, 내년 아파트 공시가격 역시 올해 1월 1일과 내년 1월 1일 사이 시세가 얼마나 움직였는지가 그대로 결정합니다. 서울 아파트값이 올해 대부분 오른 만큼 3월 발표에서도 서울이 높게 나올 가능성이 있지만, 숫자는 그때 확인해야 합니다.</p>

  <p>그래서 아파트 소유자가 이번 열람에서 할 일은 없습니다. 3월 열람 때는 같은 단지 같은 평형의 다른 동·층 가격과 내 집을 견줘 보는 것이 가장 쉬운 확인 방법입니다. 공시가격은 1월 1일 시세가 기준이라 연말에 거래가가 내려갔더라도 그 하락분이 덜 반영될 수 있다는 점도 기억해 둘 만합니다.</p>

  <h3>2027 공시가격, 지금 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 2027 공시가격, 지금 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="gsp1216-06-check.png" src="../images/cards/report/gsp1216-06-check.png" alt="체크포인트 카드 · 1. 열람, 2. 의견제출, 3. 4월 개별 공시" loading="lazy" width="1080" height="1080">
    <figcaption>지금 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>열람</strong>. 단독주택·땅을 가졌다면 공시가격알리미에서 주변 표준 가격을 봅니다.</li>
    <li><strong>의견제출</strong>. 시세와 다르다고 보면 근거 자료와 함께 1월 4일까지 냅니다.</li>
    <li><strong>봄 개별 공시</strong>. 내 집 개별 가격과 아파트 공시가격은 봄에 다시 열람할 수 있습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>2027 공시가격</strong>(안)은 전국 표준주택 2.83%, 표준지 3.64% 올랐고 서울은 단독주택 5.45%, 토지 5.37%로 가장 많이 올랐습니다. 시세반영률은 동결이라 오름폭은 대부분 시세 상승분입니다. <span class="mark">열람과 의견제출은 1월 4일까지, 확정 공시는 1월 22일입니다.</span> 아파트 공시가격은 3월에 따로 나오므로 그때 다시 확인하면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 세무 상담이 아닙니다. 상승률은 국토교통부가 발표한 '안' 기준이며 의견청취와 심의를 거쳐 1월 22일 확정됩니다. 예시 계산은 평균 상승률을 단순 적용한 것입니다. 정확한 가격은 부동산 공시가격알리미와 관할 시·군·구청에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 국토교통부 보도자료 2027년 표준지·표준주택 공시가격(안) 열람(2026-12-15) · 파이낸셜뉴스·이코리아·국세신문 공시가격(안) 보도(2026-12-15) · 뉴시스 2026년 표준주택·표준지 공시가격(2025-12-17) · 뉴시스 2027년 시세반영률 동결 보도(2026-11-22) · 도봉구청 2026년 개별·공동주택가격 공시 일정<br>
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
KW = "2027 공시가격"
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
