# -*- coding: utf-8 -*-
"""심리테스트 상자 (test.niceluckydays.com) 정적 페이지 생성기.

사용:  GA_ID=G-B6R2PBMDW1 python3 build.py
-> index.html, 6개 테스트 페이지, about.html, privacy.html, sitemap.xml, robots.txt, styles.css
"""
import json
import os

from content import TESTS

SITE = "심리테스트 상자"
HOST = "https://test.niceluckydays.com"
PUB = "ca-pub-7905972440351261"
GA_ID = os.environ.get("GA_ID", "G-B6R2PBMDW1")
CSS_VER = "20261207a"
UPDATED = "2026년 12월 4일"  # 개인정보처리방침 시행일
REVIEWED = "2026년 12월 29일"
OUT = os.path.dirname(os.path.abspath(__file__))
FAMILY_CSS = os.path.join(OUT, "family-bar.css")

FAMILY = [
    ("🧮", "계산기", "https://tools.niceluckydays.com/", "tools"),
    ("🔮", "운세", "https://fortune.niceluckydays.com/", "fortune"),
    ("🧠", "게임", "https://game.niceluckydays.com/", "game"),
    ("✨", "이모지", "https://emoji.niceluckydays.com/", "emoji"),
    ("✍️", "글자수", "https://text.niceluckydays.com/", "text"),
    ("🧪", "테스트", HOST + "/", "test"),
]

NAV_SHORT = {"money": "돈", "love": "연애", "burnout": "멘탈",
             "animal": "동물", "travel": "여행", "luck2027": "행운"}
NAV = [("index.html", "홈", "home")] + [
    (t["file"], NAV_SHORT.get(t["slug"], t["nav"]), t["slug"]) for t in TESTS
]


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def family_bar(current):
    items = []
    for ico, label, href, key in FAMILY:
        cur = ' class="is-current" aria-current="page"' if key == current else ""
        items.append('    <a href="%s"%s><span class="fb-ico" aria-hidden="true">%s</span>%s</a>'
                     % (href, cur, ico, label))
    return ('<nav class="family-bar" aria-label="같은 곳에서 만든 무료 사이트">\n'
            '  <div class="container family-bar-inner">\n' + "\n".join(items) +
            '\n  </div>\n</nav>')


def site_header(active):
    nav = []
    for href, label, key in NAV:
        cls = ' class="is-active" aria-current="page"' if key == active else ""
        nav.append('<a href="%s"%s>%s</a>' % (href, cls, label))
    return """<a class="skip-link" href="#main">본문으로 바로가기</a>

%s

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="%s 홈">
      <span class="brand-mark" aria-hidden="true">🧪</span>
      <span class="brand-name">%s</span>
    </a>
    <nav class="site-nav" aria-label="테스트 메뉴">
      %s
    </nav>
  </div>
</header>""" % (family_bar("test"), SITE, SITE, "".join(nav))


FOOTER = """<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      <strong>심리테스트 상자</strong> · test.niceluckydays.com<br>
      회원가입·설치 없이 3분이면 끝나는 무료 심리테스트. 결과는 브라우저에서만 계산합니다.
    </div>
    <div class="links">
      %s
      <a href="about.html">사이트 소개</a>
      <a href="privacy.html">개인정보처리방침</a>
    </div>
    <div class="fam">
      <a href="https://tools.niceluckydays.com/">계산기</a>
      <a href="https://fortune.niceluckydays.com/">운세</a>
      <a href="https://game.niceluckydays.com/">게임</a>
      <a href="https://emoji.niceluckydays.com/">이모지</a>
      <a href="https://text.niceluckydays.com/">글자수</a>
    </div>
  </div>
</footer>""" % "".join('<a href="%s">%s</a>' % (t["file"], t["nav"]) for t in TESTS)


def head(title, desc, path, keywords, ld, og="assets/og-cover.png"):
    url = HOST + path
    ga = ""
    if GA_ID:
        ga = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '%s');
</script>
""" % (GA_ID, GA_ID)
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
%s<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="%s">
<meta name="theme-color" content="#6d28d9">
<link rel="canonical" href="%s">

<!-- Open Graph / Twitter -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="%s">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/%s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s/%s">

<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E%%3Crect width='64' height='64' rx='16' fill='%%236d28d9'/%%3E%%3Ctext x='32' y='45' font-size='32' text-anchor='middle'%%3E%%F0%%9F%%A7%%AA%%3C/text%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="styles.css?v=%s">

<!-- Google AdSense -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>

<script type="application/ld+json">
%s
</script>
%s</head>
<body>
""" % (ga, esc(title), esc(desc), esc(keywords), SITE, url, SITE, esc(title), esc(desc), url,
       HOST, og, esc(title), esc(desc), HOST, og, CSS_VER, PUB, ld_json, "")


def ad(slot, fmt="horizontal", h=100):
    return """  <div class="ad-slot" aria-label="광고">
    <ins class="adsbygoogle"
         style="display:block;width:100%%;height:%dpx"
         data-ad-client="%s"
         data-ad-slot="%s"
         data-ad-format="%s"
         data-full-width-responsive="false"></ins>
    <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
  </div>""" % (h, PUB, slot, fmt)


def page(title, desc, path, keywords, ld, body, active):
    html = head(title, desc, path, keywords, ld)
    html += site_header(active) + "\n\n"
    html += body
    html += "\n\n" + FOOTER
    html += '\n<script src="quiz.js?v=%s"></script>\n</body>\n</html>\n' % CSS_VER
    return html


def faq_ld(path, faqs):
    return {
        "@type": "FAQPage",
        "@id": HOST + path + "#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
        ],
    }


# ------------------------------------------------------------------ 테스트별 FAQ
GENERAL_FAQ = [
    ("무료인가요? 회원가입을 해야 하나요?",
     "전부 무료이고 회원가입도 없습니다. 사이트를 열어 바로 시작하면 되고, 설치나 개인정보 입력도 필요 없습니다. 운영은 광고 수익으로 합니다."),
    ("결과는 어떻게 계산되나요?",
     "선택한 답에 따라 유형별 점수를 더합니다. 최고점이 같으면 유형 목록에서 앞에 있는 유형을 표시합니다. 답변별 점수는 브라우저에서 계산합니다. 공유 링크에는 결과 유형만 담깁니다."),
    ("결과를 저장하거나 친구에게 보낼 수 있나요?",
     "결과 화면 아래의 ‘결과 이미지 저장’을 누르면 카드 이미지(PNG)로 저장하거나 공유할 수 있고, ‘결과 링크 복사’로 주소를 보낼 수도 있습니다. 주소를 열면 같은 결과가 바로 보입니다."),
    ("휴대폰에서도 할 수 있나요?",
     "네. 같은 주소를 휴대폰 브라우저로 열면 그대로 동작합니다. 문항마다 버튼이 넓어 엄지로도 누르기 쉽게 만들어 두었습니다."),
]

TEST_FAQ = {
    "money": [
        ("이 테스트 결과로 재테크를 해도 되나요?",
         "아니요. 소비 습관을 돌아보는 재미용 테스트이고 투자 조언이 아닙니다. 결과에서 나온 ‘이번 달 바꿀 것 하나’만 실행해 봐도 충분합니다."),
        ("돈이 새는 곳은 어떻게 찾나요?",
         "평소 결제 습관에 대한 답으로 소비 유형을 고릅니다. 실제 지출액은 명세서에서 확인하세요. 예를 들어 한 번에 3,000원씩 30번 결제하면 9만 원, 100번 결제하면 30만 원입니다."),
        ("2027년 재물운은 어떻게 보나요?",
         "유형별로 2027년에 어떤 방식으로 돈이 움직이는지 한 줄로 정리했습니다. 운세가 아니라 소비 습관에 맞춘 제안이니 참고만 하세요."),
        ("10문항이면 얼마나 걸리나요?",
         "빠르면 1분 30초, 천천히 읽어도 3분 정도입니다."),
    ],
    "love": [
        ("티를 안 내는 게 문제인가요?",
         "아니요. 표현이 적은 것도 매력입니다. 다만 상대가 알아챌 기회를 아예 주지 않으면 마음이 전달되지 않습니다. 결과의 ‘이번에 바꿀 것’을 참고해 보세요."),
        ("밀당은 해야 하나요?",
         "이 테스트는 밀당을 권하지 않습니다. 내가 지금 어떤 방식으로 거리를 두고 있는지 아는 것이 목적입니다. 상대를 흔들려고 쓰는 밀당은 오래가지 않습니다."),
        ("궁합은 어떤 기준인가요?",
         "내 유형의 약점을 채워 주는 유형을 골라 소개합니다. 실제 궁합은 두 사람의 대화 방식에 달려 있으니 재미로만 보세요."),
        ("결과 링크를 보내면 상대도 볼 수 있나요?",
         "네. 링크를 열면 같은 결과 화면이 나옵니다. 내가 어떤 답을 골랐는지는 보이지 않습니다."),
    ],
    "burnout": [
        ("이 테스트로 번아웃을 진단할 수 있나요?",
         "아니요. 의학적 진단이 아니라 스스로 상태를 점검하는 도구입니다. 잠들기 어렵거나 일상이 힘든 상태가 2주 이상 이어지면 전문가 상담을 권합니다."),
        ("결과의 배터리 색은 무슨 뜻인가요?",
         "색으로 유형을 구분해 보여 줍니다. 문항의 답에 따라 붙인 이름과 그림으로, 질환의 발생 확률이나 중증도를 나타내지 않습니다."),
        ("이 테스트로 피로의 원인을 알 수 있나요?",
         "여덟 문항으로 피로의 원인을 알아낼 수는 없습니다. 최근 어떤 날에 특히 지쳤는지 떠올려 보는 데 활용하세요."),
        ("주변 사람에게 결과를 보여 줘도 되나요?",
         "도움이 될 때가 있습니다. 다만 ‘너는 위험하다’는 식으로 말하기보다 내가 지금 어떤 상태인지 설명하는 데 쓰는 편이 좋습니다."),
    ],
    "animal": [
        ("동물 성격 테스트는 어떤 기준인가요?",
         "갈등 상황, 처음 만난 사람들, 화가 났을 때, 일을 시작할 때의 행동을 묻고, 그 패턴을 여우·고양이·골든리트리버·늑대·수달·부엉이·고슴도치·판다로 풀었습니다."),
        ("MBTI와 비슷한 건가요?",
         "아니요. MBTI처럼 사람을 분류하려는 게 아니라, 특정 상황에서 내가 어떤 방식으로 움직이는지 보는 데 초점을 맞췄습니다."),
        ("결과가 마음에 안 들어요.",
         "유형마다 강점과 조심할 점을 같이 적었습니다. 마음에 안 드는 부분은 지금의 나를 설명하는 문장이 아니라, 바꿀 수 있는 습관으로 읽어 보세요."),
        ("친구 결과와 비교해도 되나요?",
         "재미로 비교해 보세요. 결과 링크를 보내면 친구도 같은 화면을 볼 수 있습니다."),
    ],
    "travel": [
        ("추천 여행지는 어떻게 고르나요?",
         "내 여행 성향에 맞는 스타일을 고르고, 그 스타일에 어울리는 국내·해외 후보지를 몇 곳 적었습니다. 계절과 예산에 따라 달라질 수 있습니다."),
        ("지금 당장 예약해야 하나요?",
         "아니요. 이 테스트는 취향을 정리하는 용도입니다. 항공·숙소 가격과 운영 시간은 방문 전에 공식 사이트에서 확인하세요."),
        ("혼자 여행이 안전한가요?",
         "유형과 관계없이 안전이 먼저입니다. 일몰 시간, 하산로, 숙소 위치를 확인하고, 첫날과 마지막 날은 이동을 줄이는 편이 좋습니다."),
        ("8문항이면 얼마나 걸리나요?",
         "약 2분이 걸립니다. 결과를 보고 마음에 드는 곳을 메모해 두세요."),
    ],
    "luck2027": [
        ("행운 키워드는 어떻게 정하나요?",
         "지금 끌리는 선택과 올해 아쉬웠던 일을 묻고, 그 답에서 2027년에 힘이 될 단어 하나를 고릅니다. 운세가 아니라 새해 계획의 힌트입니다."),
        ("행운의 색과 시간은 무슨 의미인가요?",
         "재미로 보는 항목입니다. 그 색을 하나 사 두거나, 그 시간에 중요한 일을 잡아 보는 정도로 가볍게 쓰세요."),
        ("2027년 운세는 어디서 더 볼 수 있나요?",
         "생년월일로 보고 싶다면 2027 신년운세를, 카드를 한 장 뽑아 보고 싶다면 원카드 타로를 열어 보세요."),
        ("결과를 저장할 수 있나요?",
         "결과 화면의 ‘결과 이미지 저장’을 누르면 카드 이미지로 남길 수 있습니다. 새해 목표로 붙여 두기 좋습니다."),
    ],
}


def faq_answer_html(text):
    # JSON-LD에는 원래 문장을 두고, 화면에서 두 기능으로 바로 연결한다.
    return (esc(text)
            .replace("2027 신년운세", '<a href="https://fortune.niceluckydays.com/">2027 신년운세</a>')
            .replace("원카드 타로", '<a href="https://fortune.niceluckydays.com/tarot.html">원카드 타로</a>'))


def possible_results(t):
    """quiz.js의 채점과 동점 순서를 따라 완료 시 볼 수 있는 유형만 미리 보여 준다.
    공유 주소와 궁합에는 원래 목록이 필요하므로 quiz-data는 그대로 둔다.
    """
    keys = list(t["types"])
    totals = {(0,) * len(keys)}
    for question in t["questions"]:
        choices = [tuple(score.get(key, 0) for key in keys) for _, score in question["a"]]
        totals = {tuple(a + b for a, b in zip(total, choice))
                  for total in totals for choice in choices}
    winners = {keys[total.index(max(total))] for total in totals}
    return [t["types"][key] for key in keys if key in winners]


def type_preview(results):
    items = []
    for ty in results:
        items.append('<div class="type-item"><span class="ti-emoji" aria-hidden="true">%s</span>'
                     '<div><strong>%s</strong><span>%s</span></div></div>'
                     % (ty["emoji"], esc(ty["name"]), esc(ty["tagline"])))
    return "\n    ".join(items)


def h1_html(t):
    if t["nav"] in t["h1"]:
        return t["h1"].replace(t["nav"], "<em>" + t["nav"] + "</em>", 1)
    parts = t["h1"].rsplit(" ", 1)
    if len(parts) == 2:
        return parts[0] + ' <em>' + parts[1] + "</em>"
    return t["h1"]


# 결과 화면의 항목과 연결되는 예시를 시작 전에도 읽을 수 있게 한다.
USE_EXAMPLES = {
    "money": ("결제 횟수 세어 보기", "‘편의점 요정’이라면 이번 달에 3,000원씩 몇 번 결제했는지 세어 보세요. 열 번이면 3만 원, 서른 번이면 9만 원입니다."),
    "love": ("답장이 늦을 때의 내 반응", "조용한 관찰자라면 기다리는 동안 궁금했던 점을, 직진러라면 먼저 건넬 약속 제안을 한 문장으로 적어 보세요."),
    "burnout": ("지난주 하루 떠올리기", "하루를 마치고 하고 싶었던 일과 실제로 한 일을 나란히 적어 보세요. 어떤 점이 달랐나요?"),
    "animal": ("갑자기 약속이 취소된다면?", "혼자 보내는 시간을 반기는 고양이와 상대 사정을 먼저 걱정하는 골든리트리버처럼, 같은 상황에서 친구와 무엇을 다르게 할지 이야기해 보세요."),
    "travel": ("숙소를 고를 기준 하나", "휴양형은 늦은 퇴실이 가능한지, 골목 탐험 도시형은 시장까지 걸어서 몇 분인지 비교해 보세요."),
    "luck2027": ("키워드로 새해 첫 주 계획 짜기", "‘정리’라면 서랍 한 칸을 비우고 ‘기록’이라면 오늘 있었던 일을 세 줄로 남겨 보세요."),
}


def test_body(t, faqs, results):
    qn = len(t["questions"])
    tn = len(results)
    payload = {
        "slug": t["slug"],
        "name": t["name"],
        "emoji": t["emoji"],
        "questions": [{"q": q["q"], "a": [{"t": o[0], "s": o[1]} for o in q["a"]]} for q in t["questions"]],
        "types": {k: {"name": v["name"], "emoji": v["emoji"], "tagline": v["tagline"],
                      "summary": v["summary"], "points": v["points"],
                      "color": list(v["color"]), "match": {"key": v["match"][0], "why": v["match"][1]}}
                  for k, v in t["types"].items()},
        "cautionLabel": "피할 말" if t["slug"] == "luck2027" else "조심할 점",
        "cautionOf": {k: (v.get("caution") or v.get("avoid") or "") for k, v in t["types"].items()},
        "facts": [],
    }
    # 유형별 고유 항목(새는 곳·궁합 등)은 페이지에 직접 쓰고, 카드에는 요약만 쓴다
    facts = []
    for k, v in t["types"].items():
        f = {"key": k}
        if "leak" in v:
            f["a"] = ("새는 곳", v["leak"]); f["b"] = ("2027년 흐름", v["fortune"]); f["c"] = ("이번 달 바꿀 것 하나", v["fix"])
        elif "rel" in v:
            f["a"] = ("대인관계", v["rel"])
        elif "where" in v:
            f["a"] = ("추천 여행지", v["where"]); f["b"] = ("이렇게 다녀오세요", v["tip"])
        elif "lucky_color" in v:
            f["a"] = ("행운의 색", v["lucky_color"]); f["b"] = ("행운의 시간", v["lucky_time"])
            f["c"] = ("이번에 할 일", v["action"])
        elif "fortune" in v:
            f["a"] = ("2027년 흐름", v["fortune"]); f["b"] = ("오늘 할 수 있는 것", v["fix"])
        facts.append(f)
    payload["facts"] = facts

    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    return """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · %d문항 · 약 %d분</span>
  <h1>%s</h1>
  <p class="lede">%s</p>
  <ul class="badges">
    <li>회원가입 없음</li>
    <li>결과 이미지 저장</li>
    <li>답변 서버 전송 없음</li>
  </ul>
</section>

<div class="container">
%s
</div>

<section class="quiz-wrap container">
  <div class="quiz-card" id="quiz">
    <div class="quiz-start" id="quizStart">
      <div class="qs-emoji" aria-hidden="true">%s</div>
      <h2>%s</h2>
      <p>%s</p>
      <div class="quiz-meta"><span>%d문항</span><span>약 %d분</span><span>결과 유형 %d가지</span></div>
      <button class="btn btn-primary btn-block" type="button" id="quizStartBtn">테스트 시작하기</button>
    </div>

    <div class="quiz-step" id="quizStep" hidden>
      <div class="quiz-progress">
        <span class="pct" id="qPct">1 / %d</span>
        <div class="bar" role="progressbar" aria-label="진행률" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i id="qBar"></i></div>
      </div>
      <div id="qBody" aria-live="polite">
        <p class="q-num" id="qNum">Q1</p>
        <h2 class="q-text" id="qText"></h2>
        <div class="q-opts" id="qOpts" role="group" aria-label="선택지"></div>
      </div>
      <div class="q-actions">
        <button class="btn btn-ghost" type="button" id="qPrev">← 이전 문항</button>
        <span class="pct" style="font-size:12px;color:var(--muted);font-weight:700">답을 고르면 다음 문항으로 넘어갑니다</span>
      </div>
    </div>

    <div class="quiz-result" id="quizResult" hidden>
      <div class="result-hero" id="resultHero">
        <div class="rh-emoji" id="rEmoji" aria-hidden="true"></div>
        <span class="rh-label">내 결과</span>
        <h2 id="rName"></h2>
        <p class="rh-tag" id="rTag"></p>
      </div>
      <div class="result-body">
        <p class="summary" id="rSummary"></p>
        <div class="fact-grid two" id="rFacts"></div>
        <ul class="points" id="rPoints"></ul>
        <div class="fact" id="rCaution"></div>
        <div class="result-actions">
          <button class="btn btn-primary" type="button" id="rSave">🖼️ 결과 이미지 저장</button>
          <button class="btn" type="button" id="rShare">🔗 결과 링크 복사</button>
        </div>
        <p class="result-toast" id="rToast" role="status"></p>
        <button class="btn btn-ghost btn-block" type="button" id="rRetry">다시 테스트하기</button>
        <p class="result-note">%s</p>
      </div>
    </div>
  </div>
</section>

<section class="section container">
  <div class="section-head">
    <h2>문항에 답하면 나오는 %d가지 유형</h2>
  </div>
  <div class="type-list">
    %s
  </div>
</section>

<section class="section container">
  <div class="section-head">
    <h2>결과를 이렇게 쓰면 좋아요</h2>
  </div>
  <div class="type-list">
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">1️⃣</span><div><strong>결과를 저장해 두기</strong><span>결과 이미지를 저장하거나 링크를 복사해 두면 나중에 다시 볼 수 있습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">2️⃣</span><div><strong>%s</strong><span>%s</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">3️⃣</span><div><strong>친구 결과와 비교하기</strong><span>링크를 보내면 친구도 같은 결과 화면을 볼 수 있습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">4️⃣</span><div><strong>다른 테스트도 해 보기</strong><span>같은 사람도 주제에 따라 다른 유형이 나옵니다. 6종을 한 번씩 해 보세요.</span></div></div>
  </div>
</section>

<section class="section container">
  <div class="section-head"><h2>다른 테스트</h2></div>
  <div class="test-grid" id="otherTests"></div>
</section>

<section class="section container">
  <div class="section-head"><h2>자주 묻는 질문</h2></div>
  <div class="faq">
    %s
  </div>
  <p class="note">문항·설명 검토일 %s · 모든 테스트는 무료이며 회원가입이 없습니다. 광고 수익으로 운영합니다.</p>
</section>

<div class="container">
%s
</div>

<script type="application/json" id="quiz-data">%s</script>
</main>""" % (
        qn, t["minutes"], h1_html(t), esc(t["intro"]),
        ad("6595337008"), t["emoji"], esc(t["name"]), esc(t["card_desc"]), qn, t["minutes"], tn, qn,
        esc(t["result_note"]), tn, type_preview(results),
        *map(esc, USE_EXAMPLES[t["slug"]]),
        "\n    ".join("<details%s><summary>%s</summary><p>%s</p></details>"
                     % (" open" if i == 0 else "", esc(q), faq_answer_html(a)) for i, (q, a) in enumerate(faqs)),
        REVIEWED, ad("2808135239", "rectangle", 250), data_json)


def other_tests_html(current_slug):
    return "\n      ".join(
        '<a class="test-card" href="%s"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">%s</span>'
        '<h3>%s</h3></div><p>%s</p><div class="tc-meta"><span>%d문항</span><span>%s</span></div></a>'
        % (x["file"], x["emoji"], esc(x["name"]), esc(x["card_desc"]), len(x["questions"]), esc(x["category"]))
        for x in TESTS if x["slug"] != current_slug)


# ------------------------------------------------------------------ 홈
HOME_FAQ = [
    ("심리테스트 상자는 무료인가요?",
     "네. 6개 테스트 모두 무료이고 회원가입도 없습니다. 광고 수익으로 운영하며, 결제나 로그인을 요구하지 않습니다."),
    ("결과는 믿을 수 있나요?",
     "재미로 보는 성격·습관 테스트입니다. 심리 진단이나 운세의 정답이 아니며, 내 행동을 돌아보는 거울로 쓰는 것을 목표로 합니다. 번아웃 테스트 역시 의학적 진단이 아닙니다."),
    ("답한 내용이 저장되거나 전송되나요?",
     "아니요. 모든 계산은 브라우저 안에서만 이루어지고, 답변은 서버로 보내지 않습니다. 새로고침하면 처음부터 다시 시작합니다."),
    ("결과를 이미지로 저장할 수 있나요?",
     "결과 화면의 ‘결과 이미지 저장’ 버튼을 누르면 카드 이미지(PNG)로 저장하거나 공유할 수 있습니다. ‘결과 링크 복사’로 주소를 보낼 수도 있습니다."),
    ("테스트는 얼마나 걸리나요?",
     "8문항 테스트는 1~2분, 10문항 테스트는 2~3분입니다. 문항마다 답을 고르면 바로 다음 문항으로 넘어갑니다."),
    ("다른 무료 사이트도 있나요?",
     "같은 곳에서 계산기(tools), 운세(fortune), 두뇌 게임(game), 이모지(emoji), 글자수(text) 사이트를 무료로 운영하고 있습니다. 화면 맨 위 바에서 바로 이동할 수 있습니다."),
]


def home_body():
    cards = "\n      ".join(
        '<a class="test-card" href="%s"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">%s</span>'
        '<h3>%s</h3></div><p>%s</p><div class="tc-meta"><span>%d문항</span><span>약 %d분</span><span>%s</span></div></a>'
        % (t["file"], t["emoji"], esc(t["name"]), esc(t["card_desc"]), len(t["questions"]), t["minutes"], esc(t["category"]))
        for t in TESTS)
    return """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · 회원가입 없음 · 3분</span>
  <h1>무료 심리테스트 6종 – <em>3분이면 내 유형</em>이 나옵니다</h1>
  <p class="lede">돈이 새는 곳, 연애할 때의 밀당, 지금 내 멘탈, 동물로 보는 성격, 어울리는 여행지, 2027년 행운 키워드. 6개 테스트를 한곳에 모았습니다. 답을 고르면 바로 다음 문항으로 넘어가고, 끝나면 결과 카드를 이미지로 저장해 친구에게 보낼 수 있습니다.</p>
  <ul class="badges">
    <li>6종 전부 무료</li>
    <li>결과 이미지 저장</li>
    <li>답변 서버 전송 없음</li>
  </ul>
</section>

<section class="section container">
  <div class="section-head">
    <h2>어떤 테스트부터 할까요</h2>
    <p>지금 마음에 걸리는 것부터 고르면 됩니다.</p>
  </div>
  <div class="test-grid">
      %s
  </div>
</section>

<div class="container">
%s
</div>

<section class="section container">
  <div class="section-head">
    <h2>심리테스트 상자가 다른 점</h2>
  </div>
  <div class="type-list">
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">⏱️</span><div><strong>3분 안에 끝납니다</strong><span>문항마다 답을 고르면 바로 넘어갑니다. 이전 문항으로 돌아가 고칠 수 있습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🖼️</span><div><strong>결과를 이미지로 저장</strong><span>결과 카드를 PNG로 저장하거나 링크로 보낼 수 있습니다. SNS에 올리기 좋은 크기입니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🔒</span><div><strong>답변을 보내지 않습니다</strong><span>모든 계산은 브라우저에서만. 로그인도, 개인정보 입력도 없습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🧭</span><div><strong>바로 쓸 수 있는 한 가지</strong><span>여행 결과로는 후보지를, 소비 유형으로는 이번 달에 바꿀 습관을 골라 보세요.</span></div></div>
  </div>
</section>

<section class="section container">
  <div class="section-head"><h2>자주 묻는 질문</h2></div>
  <div class="faq">
    %s
  </div>
  <p class="note">문항·설명 검토일 %s · 모든 테스트는 무료이며 회원가입이 없습니다. 광고 수익으로 운영합니다.</p>
</section>

<div class="container">
%s
</div>
</main>""" % (cards, ad("6595337008"),
              "\n    ".join("<details%s><summary>%s</summary><p>%s</p></details>"
                           % (" open" if i == 0 else "", esc(q), esc(a)) for i, (q, a) in enumerate(HOME_FAQ)),
              REVIEWED, ad("2808135239", "rectangle", 250))


# ------------------------------------------------------------------ 소개·개인정보
ABOUT_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">사이트 소개</span>
  <h1>심리테스트 상자</h1>
  <p class="lede">돈, 연애, 멘탈, 성격, 여행, 운세. 여섯 가지 주제의 무료 심리테스트를 모았습니다. 회원가입도 설치도 없고, 답변은 서버로 보내지 않습니다.</p>
</section>

<section class="section container">
  <div class="section-head"><h2>왜 만들었나</h2></div>
  <p>심리테스트를 하려고 사이트에 들어가면 보통 세 가지를 먼저 만납니다. 긴 광고, 로그인 화면, 그리고 ‘정확한 결과를 보려면 결제하세요’라는 문구. 재미로 보려는 사람에게는 너무 무거운 절차입니다. 그래서 문제를 읽고, 답을 고르고, 3분 안에 결과를 저장하는 것까지만 담은 사이트를 만들었습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>무엇을 할 수 있나</h2></div>
  <div class="type-list">
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">💰</span><div><strong>돈이 새는 곳 테스트</strong><span>소액 결제, 구독, 할인, 배달, 사람에게 쓰는 돈 중 어디로 새는지 8가지 유형으로 봅니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">💘</span><div><strong>연애·밀당 스타일 테스트</strong><span>좋아하는 마음이 새어 나오는 방식과 잘 맞는 유형을 찾습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🔋</span><div><strong>번아웃 테스트</strong><span>지난 2주간의 일과 휴식을 돌아보는 질문 8개입니다. 진단에 사용할 수 없습니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🦊</span><div><strong>동물 성격 테스트</strong><span>상황별 행동으로 성격을 8마리 동물로 풀어 봅니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">✈️</span><div><strong>여행지 유형 테스트</strong><span>휴양·도시·자연·문화·액티비티·혼자 여행 중 맞는 스타일과 후보지를 알려 줍니다.</span></div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">✨</span><div><strong>2027 행운 키워드 테스트</strong><span>새해에 힘이 될 단어 하나와 행운의 색·시간을 골라 줍니다.</span></div></div>
  </div>

  <div class="section-head" style="margin-top:26px"><h2>같은 곳에서 만든 무료 사이트</h2></div>
  <div class="test-grid">
    <a class="test-card" href="https://tools.niceluckydays.com/"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">🧮</span><h3>계산기 상자</h3></div><p>연말정산 환급금, 자동차세, 실업급여, 연봉 실수령액 등 생활 계산기.</p><div class="tc-meta"><span>무료</span></div></a>
    <a class="test-card" href="https://fortune.niceluckydays.com/"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">🔮</span><h3>운세 상자</h3></div><p>2027 신년운세, 토정비결, 타로, 삼재를 무료로 봅니다.</p><div class="tc-meta"><span>무료</span></div></a>
    <a class="test-card" href="https://game.niceluckydays.com/"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">🧠</span><h3>두뇌 건강 게임</h3></div><p>초성 퀴즈, 기억력, 지뢰찾기, 스도쿠, 숨은 단어 찾기.</p><div class="tc-meta"><span>무료</span></div></a>
    <a class="test-card" href="https://emoji.niceluckydays.com/"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">✨</span><h3>이모지 상자</h3></div><p>특수문자·이모티콘·카오모지·하트를 복사해 씁니다.</p><div class="tc-meta"><span>무료</span></div></a>
    <a class="test-card" href="https://text.niceluckydays.com/"><div class="tc-top"><span class="tc-emoji" aria-hidden="true">✍️</span><h3>글자수 상자</h3></div><p>글자수·바이트·인스타 줄바꿈·텍스트 정리.</p><div class="tc-meta"><span>무료</span></div></a>
  </div>

  <p class="note">문의나 오류 제보는 사이트 운영자 메일로 보내 주세요. 광고 수익으로 서버와 도메인 비용을 충당하며 모든 테스트는 무료입니다.</p>
</section>
</main>"""

PRIVACY_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">개인정보처리방침</span>
  <h1>개인정보처리방침</h1>
  <p class="lede">심리테스트 상자(test.niceluckydays.com)는 회원가입을 받지 않으며, 테스트 답변을 서버로 전송하거나 저장하지 않습니다.</p>
</section>

<section class="section container">
  <div class="section-head"><h2>1. 테스트 답변의 처리</h2></div>
  <p>문항 선택과 결과 계산은 모두 이용자의 브라우저 안에서 자바스크립트로 이루어집니다. 선택한 답은 어느 서버로도 보내지 않으며, 페이지를 새로고침하면 사라집니다. 결과 링크를 복사할 때 주소에 결과 유형만 붙고, 답변 내용은 포함되지 않습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>2. 수집하는 정보</h2></div>
  <p>별도의 회원 정보를 수집하지 않습니다. 다만 방문 통계를 위해 Google Analytics(GA4)를 사용하며, 이 과정에서 쿠키와 접속 기록(방문 페이지, 브라우저 종류, 대략적인 지역)이 구글에 수집될 수 있습니다. 이 정보는 개인을 식별하는 데 쓰이지 않습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>3. 광고</h2></div>
  <p>이 사이트는 Google AdSense 광고를 게재합니다. 구글과 그 파트너는 쿠키를 사용해 이용자의 이전 방문 기록을 바탕으로 광고를 표시할 수 있습니다. 구글의 광고 쿠키는 <a href="https://policies.google.com/technologies/ads?hl=ko" rel="noopener" target="_blank">광고 관련 정책 페이지</a>에서 거부할 수 있습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>4. 결과 이미지</h2></div>
  <p>결과 이미지는 이용자의 브라우저에서 직접 만들어 저장됩니다. 이미지 파일은 서버로 전송되지 않습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>5. 외부 링크</h2></div>
  <p>같은 곳에서 만든 다른 무료 사이트로 이동하는 링크가 있습니다. 이동한 사이트의 개인정보처리방침이 각각 적용됩니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>6. 문의</h2></div>
  <p>개인정보 관련 문의는 사이트 운영자 메일로 받습니다. 방침이 바뀌면 이 페이지에 반영합니다.</p>
  <p class="note">시행일: %s</p>
</section>
</main>""" % UPDATED


# ------------------------------------------------------------------ 쓰기
def write(name, html):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        if name == 'travel.html':
            html = html.replace('</head>', '  <link rel="stylesheet" href="reading-guide.css?v=20261214">\n</head>')
            html = html.replace('</body>', '<script src="reading-guide.js?v=20261214"></script>\n</body>')
        # 12월 쿠팡 파트너스 시범 운영. 지정한 페이지에만 한 곳씩 표시한다.
        partner_before = {'index.html': '<section class="section container">\n  <div class="section-head"><h2>자주 묻는 질문', 'travel.html': '<section class="section container">\n  <div class="section-head"><h2>다른 테스트'}.get(name)
        if partner_before:
            if html.count(partner_before) != 1:
                raise ValueError("광고 위치 확인 필요 " + name)
            html = html.replace('</head>', '<link rel="stylesheet" href="partner-feature.css?v=261214b">\n' + '</head>')
            html = html.replace(partner_before, '<aside id="nld-partner" aria-label="쿠팡 파트너스 광고" hidden></aside>\n<script defer src="partner-feature.js?v=261214"></script>\n' + partner_before)
        if name.endswith('.html'):
            html = html.replace('href="index.html"', 'href="/"')
        f.write(html)
    print("wrote", name, len(html))


# styles.css = site.css + 패밀리 바 CSS
base_css = open(os.path.join(OUT, "site.css"), encoding="utf-8").read().rstrip()
bar_css = open(FAMILY_CSS, encoding="utf-8").read().rstrip()
with open(os.path.join(OUT, "styles.css"), "w", encoding="utf-8") as f:
    f.write(base_css + "\n\n" + bar_css + "\n")
print("wrote styles.css")

# 홈
home_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": HOST + "/#website", "url": HOST + "/", "name": SITE,
         "inLanguage": "ko-KR",
         "description": "돈·연애·멘탈·성격·여행·운세 6가지 무료 심리테스트. 3분이면 결과가 나오고 결과 카드를 이미지로 저장할 수 있습니다."},
        {"@type": "ItemList", "name": "무료 심리테스트 6종",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t["name"],
                              "url": HOST + "/" + t["file"]} for i, t in enumerate(TESTS)]},
        faq_ld("/", HOME_FAQ),
    ],
}
write("index.html", page(
    "무료 심리테스트 6종 – 재물운·연애·번아웃·성격·여행·2027 행운 | 심리테스트 상자",
    "돈이 새는 곳, 연애 밀당, 멘탈·번아웃, 동물 성격, 여행지, 2027 행운 키워드까지 무료 심리테스트 6종. 회원가입 없이 3분이면 결과가 나오고, 결과 카드를 이미지로 저장해 공유할 수 있습니다.",
    "/",
    "무료 심리테스트, 심리테스트 모음, 재물운 테스트, 연애 테스트, 번아웃 테스트, 성격 테스트, 여행지 테스트, 2027 운세",
    home_ld, home_body(), "home"))

# 각 테스트
for t in TESTS:
    faqs = TEST_FAQ[t["slug"]] + GENERAL_FAQ[:2]
    results = possible_results(t)
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication", "@id": HOST + "/" + t["file"] + "#app",
             "name": t["name"], "url": HOST + "/" + t["file"],
             "applicationCategory": "LifestyleApplication", "operatingSystem": "Web",
             "inLanguage": "ko-KR", "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
             "featureList": ["%d문항으로 결과 유형 %d가지" % (len(t["questions"]), len(results)),
                             "결과 이미지(PNG) 저장", "결과 링크 공유", "답변 서버 전송 없음"]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": SITE, "item": HOST + "/"},
                {"@type": "ListItem", "position": 2, "name": t["name"], "item": HOST + "/" + t["file"]}]},
            faq_ld("/" + t["file"], faqs),
        ],
    }
    html = page(t["title"], t["desc"], "/" + t["file"], t["keywords"], ld, test_body(t, faqs, results), t["slug"])
    html = html.replace('<div class="test-grid" id="otherTests"></div>',
                        '<div class="test-grid" id="otherTests">\n      ' + other_tests_html(t["slug"]) + "\n  </div>")
    if t["slug"] == "travel":
        marker = '<section class="section container">\n  <div class="section-head">\n    <h2>결과를 이렇게 쓰면 좋아요</h2>'
        if html.count(marker) != 1:
            raise ValueError("여행 일정 위치 확인 필요")
        weekend = """<section class="section container" aria-labelledby="weekendTitle">
  <div class="section-head">
    <h2 id="weekendTitle">같은 바닷마을에서 보내는 두 가지 주말</h2>
    <p>토요일 오후에 도착해 일요일 점심에 떠나는 1박 2일입니다. 숙소는 해변과 시장 사이에 있다고 가정해 보세요.</p>
  </div>
  <div class="type-list">
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🏝️</span><div>
      <strong>아무것도 안 하는 휴양형</strong>
      <p style="margin:6px 0;font-size:15px">토요일에는 숙소에서 낮잠을 자고 해 질 무렵 해변만 잠깐 걷습니다.</p>
      <p style="margin:0;font-size:15px">일요일에는 늦은 아침을 먹고 방에서 책을 읽다가 나옵니다. 숙소를 고를 때 퇴실 시간을 먼저 확인하세요.</p>
    </div></div>
    <div class="type-item"><span class="ti-emoji" aria-hidden="true">🏙️</span><div>
      <strong>골목 탐험 도시형</strong>
      <p style="margin:6px 0;font-size:15px">토요일에는 시장에서 간식을 사고 골목을 걷다가 내일 들를 가게 한 곳을 표시해 둡니다.</p>
      <p style="margin:0;font-size:15px">일요일에는 그 가게에 들른 뒤 다른 골목으로 돌아옵니다. 일요일 영업 여부부터 확인해 두세요.</p>
    </div></div>
  </div>
  <p class="note">두 유형이 함께 간다면 토요일 오후는 각자 보내고, 해 질 무렵 해변에서 만나는 약속 하나만 잡아 보세요.</p>
</section>

"""
        html = html.replace(marker, weekend + marker)
    write(t["file"], html)

write("about.html", page(
    "사이트 소개 – 무료 심리테스트 6종 | 심리테스트 상자",
    "심리테스트 상자는 재물운·연애·멘탈·성격·여행·운세 6가지 무료 심리테스트를 모은 사이트입니다. 회원가입·설치 없이 3분이면 결과가 나오고 답변은 서버로 보내지 않습니다.",
    "/about.html", "심리테스트 상자, 무료 심리테스트, 사이트 소개",
    {"@context": "https://schema.org", "@type": "AboutPage", "url": HOST + "/about.html", "name": "사이트 소개"},
    ABOUT_BODY, "about"))

write("privacy.html", page(
    "개인정보처리방침 – 무료 심리테스트 상자",
    "심리테스트 상자는 회원가입을 받지 않고 테스트 답변을 서버로 전송하지 않습니다. 쿠키·광고·방문 통계 처리 방침을 안내합니다.",
    "/privacy.html", "개인정보처리방침, 심리테스트 상자",
    {"@context": "https://schema.org", "@type": "WebPage", "url": HOST + "/privacy.html", "name": "개인정보처리방침"},
    PRIVACY_BODY, "privacy"))

# sitemap / robots / ads.txt / CNAME
urls = [("/", "1.0", "daily")] + [("/" + t["file"], "0.9", "weekly") for t in TESTS] + [
    ("/about.html", "0.3", "monthly"), ("/privacy.html", "0.2", "yearly")]
SITEMAP = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
# 본문·표제 등 주요 변경이 확인된 페이지만 실제 공개일을 기록한다.
LASTMOD = {}
for path, prio, freq in urls:
    mod = "<lastmod>%s</lastmod>" % LASTMOD[path] if path in LASTMOD else ""
    SITEMAP.append("  <url><loc>%s%s</loc>%s<changefreq>%s</changefreq><priority>%s</priority></url>"
                   % (HOST, path, mod, freq, prio))
SITEMAP.append("</urlset>")
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(SITEMAP) + "\n")
print("wrote sitemap.xml", len(urls), "urls")

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % HOST)
print("wrote robots.txt")

with open(os.path.join(OUT, "ads.txt"), "w", encoding="utf-8") as f:
    f.write("google.com, pub-7905972440351261, DIRECT, f08c47fec0942fa0\n")
print("wrote ads.txt")

with open(os.path.join(OUT, "CNAME"), "w", encoding="utf-8") as f:
    f.write("test.niceluckydays.com\n")
with open(os.path.join(OUT, ".nojekyll"), "w", encoding="utf-8") as f:
    f.write("")
print("wrote CNAME, .nojekyll")
