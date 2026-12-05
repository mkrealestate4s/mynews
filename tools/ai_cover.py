"""1번 카드(대표 이미지) AI 그림 — 2026-12-05 대표 "요즘 무료 이미지 생성 툴 많은데 첫 번째 대표 이미지에 이용".

무료 그림: 대표 Cloudflare 계정의 비공개 Worker(FLUX.1 schnell, 하루 ~25장 무료).
주소·열쇠는 환경 변수 CF_IMG_URL · CF_IMG_KEY (클라우드 환경 설정에 대표가 넣음). 값은 절대 출력·커밋하지 않는다.

사용:
  python3 tools/ai_cover.py <slug> "<영어 장면 설명>"
    → images/cards/art/<slug>-cover.jpg (1080x560, 위쪽 그림 띠) 저장, 경로를 한 줄 출력.
  환경 변수가 없거나 실패하면 종료 코드 2 + "AI 표지 건너뜀: <이유>" — 그때는 예전 글자 표지 그대로 간다(글 발행을 막지 않는다).

카드에 넣는 법: CLAUDE.md '1번 카드 AI 그림' 절 (COVER_ART_CSS 를 extra_css 에 더하고 표지 HTML 맨 위에 cover_art_html(...)).
"""
from __future__ import annotations

import io
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = "@cf/black-forest-labs/flux-1-schnell"
STYLE = ("Clean editorial illustration, soft natural light, gentle pastel palette, "
         "no text, no letters, no numbers, no signs, no logos, no watermark")

# 표지 위쪽 그림 띠 (테마 공통). 글자 영역은 아래에 그대로 — 그림 위에 겹치는 것은 eyebrow 한 줄뿐(어두운 그늘 위 흰 글자)
COVER_ART_CSS = (
    ".cover-art{position:absolute;left:0;top:0;width:1080px;height:460px;overflow:hidden}"
    ".cover-art img{width:100%;height:100%;object-fit:cover;display:block}"
    ".cover-art::after{content:'';position:absolute;left:0;right:0;bottom:0;height:150px;"
    "background:linear-gradient(to bottom,rgba(0,0,0,0),var(--bg))}"
    ".cover-art::before{content:'';position:absolute;left:0;right:0;top:0;height:160px;z-index:1;"
    "background:linear-gradient(to bottom,rgba(0,0,0,.5),rgba(0,0,0,0))}"
    ".cover-art~.top{position:relative;z-index:2}"
    ".cover-art~.top .eyebrow{color:#fff}"
    # AI 그림 표지에는 '01 / 06' 번호를 안 보인다 (2026-12-05 사용자 "이미지로 만든 표지에만 페이지번호 빼자").
    # 인스타 캐러셀(make_carousel)은 갤러리 순서 근거라 !important 로 다시 보이게 한다.
    ".cover-art~.top .pnum{visibility:hidden}"
    ".cover-art~.mid{justify-content:flex-start!important;margin-top:330px}"
    ".cover-art~.mid h1{font-size:68px!important;margin:6px 0 16px!important}"
)


def cover_art_html(slug: str) -> str:
    """표지 카드 HTML 맨 앞(top(...) 보다 앞)에 넣는다. 그러면 제목 h1 이 68px 로 줄고 글자 묶음이 그림 아래로 내려간다. 카드 HTML 은 images/cards/<theme>/ 에서 열리므로 ../art/ 경로."""
    return f'<div class="cover-art"><img src="../art/{slug}-cover.jpg" alt=""></div>'


def generate(slug: str, scene: str) -> pathlib.Path:
    url, key = os.environ.get("CF_IMG_URL", "").strip(), os.environ.get("CF_IMG_KEY", "").strip()
    if not url or not key:
        raise RuntimeError("CF_IMG_URL / CF_IMG_KEY 환경 변수가 없습니다")
    body = {"model": MODEL, "inputs": {"prompt": f"{scene}. {STYLE}", "steps": 8}, "multipart": False, "images": []}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "X-Key": key, "User-Agent": "mynews-cover/1"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data, ctype = r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"그림 서버 오류 {e.code}: {e.read().decode('utf-8', 'replace')[:200]}")
    if not ctype.startswith("image/"):
        raise RuntimeError("그림이 오지 않았습니다: " + data[:200].decode("utf-8", "replace"))
    from PIL import Image
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size   # 가로 1080 에 맞추고 가운데에서 560 높이로 자름
    im = im.resize((1080, round(h * 1080 / w)))
    top = max(0, (im.height - 560) // 2)
    im = im.crop((0, top, 1080, top + 560))
    out = ROOT / "images" / "cards" / "art" / f"{slug}-cover.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "JPEG", quality=86, optimize=True)
    return out


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit('사용: python3 tools/ai_cover.py <slug> "<영어 장면 설명>"')
    try:
        print(generate(sys.argv[1], sys.argv[2]).relative_to(ROOT).as_posix())
    except Exception as e:   # noqa: BLE001 — 표지 그림이 없어도 글은 나가야 한다
        print(f"AI 표지 건너뜀: {e}")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
