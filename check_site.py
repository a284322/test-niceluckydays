# -*- coding: utf-8 -*-
"""심리테스트 상자 로컬 검증: 390px 흐름·오버플로·결과 카드 PNG 다운로드."""
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(ROOT, "..", "..", "browser"))
PORT = 8841


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H)
srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:%d" % PORT

OVER = """() => {
  const de = document.documentElement;
  const wide = [...document.querySelectorAll('body *')].filter(e => {
    const r = e.getBoundingClientRect();
    return r.right > de.clientWidth + 1 || r.left < -1;
  }).slice(0, 8).map(e => (e.className || e.tagName) + ':' + Math.round(e.getBoundingClientRect().right));
  return { docW: de.scrollWidth, clientW: de.clientWidth, bodyScrollW: document.body.scrollWidth, wide };
}"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                              is_mobile=True, has_touch=True,
                              accept_downloads=True)
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)

    for name in ("index.html", "money.html", "love.html", "burnout.html", "animal.html", "travel.html", "luck2027.html"):
        page.goto(BASE + "/" + name, wait_until="load")
        page.wait_for_timeout(300)
        info = page.evaluate(OVER)
        print(name, "docW", info["docW"], "clientW", info["clientW"], "wide", info["wide"][:3])

    page.goto(BASE + "/index.html", wait_until="load")
    page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(OUT, "test-home-390-top.png"))
    page.screenshot(path=os.path.join(OUT, "test-home-390-full.png"), full_page=True)

    # 재물운 테스트 끝까지
    page.goto(BASE + "/money.html", wait_until="load")
    page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(OUT, "test-money-390-start.png"), full_page=True)
    page.click("#quizStartBtn")
    page.wait_for_timeout(250)
    answers = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for i, a in enumerate(answers):
        page.wait_for_selector("#qOpts .opt")
        opts = page.query_selector_all("#qOpts .opt")
        txt = opts[a].inner_text()
        opts[a].click()
        page.wait_for_timeout(200)
        print("  Q%d -> %s" % (i + 1, txt.replace("\n", " ")[:40]))
    page.wait_for_timeout(500)
    res = page.evaluate("""() => {
      const r = document.getElementById('quizResult');
      return { hidden: r.hidden, type: r.dataset.type,
               name: document.getElementById('rName').textContent,
               tag: document.getElementById('rTag').textContent,
               facts: document.querySelectorAll('#rFacts .fact').length,
               points: document.querySelectorAll('#rPoints li').length,
               url: location.search };
    }""")
    print("RESULT", res)
    page.screenshot(path=os.path.join(OUT, "test-money-390-result.png"), full_page=True)

    # PNG 저장
    try:
        with page.expect_download(timeout=15000) as dl:
            page.click("#rSave")
        d = dl.value
        path = os.path.join(OUT, "test-result-card.png")
        d.save_as(path)
        print("DOWNLOAD", d.suggested_filename, os.path.getsize(path))
    except Exception as e:
        print("DOWNLOAD FAILED:", e)

    # 캔버스 크기·링크 복사
    print("SHARE", page.evaluate("""() => {
      document.getElementById('rShare').click();
      return new Promise(r => setTimeout(() => r(document.getElementById('rToast').textContent), 300));
    }"""))

    # 다른 유형 깊은 링크
    page.goto(BASE + "/love.html?r=player", wait_until="load")
    page.wait_for_timeout(300)
    print("DEEPLINK", page.evaluate("""() => ({
        shown: !document.getElementById('quizResult').hidden,
        name: document.getElementById('rName').textContent })"""))
    page.screenshot(path=os.path.join(OUT, "test-love-390-result.png"), full_page=True)

    # 패밀리 바 측정
    bar = page.evaluate("""() => {
      const b = document.querySelector('.family-bar');
      const inner = b.querySelector('.family-bar-inner');
      const links = [...b.querySelectorAll('a')].map(a => {
        const r = a.getBoundingClientRect();
        return [a.textContent.trim(), Math.round(r.left), Math.round(r.right)];
      });
      return { scrollW: inner.scrollWidth, clientW: inner.clientWidth, links,
               barH: Math.round(b.getBoundingClientRect().height) };
    }""")
    print("BAR390", bar)

    ctx.close()

    ctx2 = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2,
                               is_mobile=True, has_touch=True)
    page2 = ctx2.new_page()
    page2.goto(BASE + "/index.html", wait_until="load")
    page2.wait_for_timeout(300)
    print("BAR360", page2.evaluate("""() => {
      const inner = document.querySelector('.family-bar-inner');
      return { scrollW: inner.scrollWidth, clientW: inner.clientWidth,
               docW: document.documentElement.scrollWidth,
               links: [...inner.querySelectorAll('a')].map(a => Math.round(a.getBoundingClientRect().right)) };
    }"""))
    page2.screenshot(path=os.path.join(OUT, "test-home-360-top.png"))
    ctx2.close()

    ctx3 = browser.new_context(viewport={"width": 1440, "height": 900})
    page3 = ctx3.new_page()
    page3.goto(BASE + "/money.html", wait_until="load")
    page3.wait_for_timeout(300)
    page3.screenshot(path=os.path.join(OUT, "test-money-1440.png"))
    print("ERRORS", errs[:10])
    ctx3.close()
    browser.close()

srv.shutdown()
