/* 심리테스트 상자 – 퀴즈 엔진 + 결과 카드(PNG) */
(function () {
  "use strict";

  var el = document.getElementById("quiz-data");
  if (!el) return;

  var TEST;
  try { TEST = JSON.parse(el.textContent); } catch (e) { return; }

  var $ = function (id) { return document.getElementById(id); };

  function stickyOffset() {
    var bar = document.querySelector(".family-bar");
    var hd = document.querySelector(".site-header");
    return (bar ? bar.offsetHeight : 0) + (hd ? hd.offsetHeight : 0) + 14;
  }
  var startView = $("quizStart"), stepView = $("quizStep"), resultView = $("quizResult");
  var qBody = $("qBody"), qOpts = $("qOpts"), qText = $("qText"), qNum = $("qNum");
  var qPct = $("qPct"), qBar = $("qBar"), prevBtn = $("qPrev");
  var answers = [];
  var current = 0;
  var finished = false;

  function track(name, params) {
    if (typeof window.gtag === "function") {
      try { window.gtag("event", name, params || {}); } catch (e) {}
    }
  }

  function typesOrder() { return Object.keys(TEST.types); }

  function scores() {
    var s = {};
    typesOrder().forEach(function (k) { s[k] = 0; });
    answers.forEach(function (ai, qi) {
      var opt = TEST.questions[qi].a[ai];
      if (!opt) return;
      for (var k in opt.s) { if (k in s) s[k] += opt.s[k]; }
    });
    return s;
  }

  function winner() {
    var s = scores(), best = null, bestV = -1;
    typesOrder().forEach(function (k) {
      if (s[k] > bestV) { bestV = s[k]; best = k; }
    });
    return best || typesOrder()[0];
  }

  function show(view) {
    startView.hidden = view !== "start";
    stepView.hidden = view !== "step";
    resultView.hidden = view !== "result";
  }

  function renderQ() {
    var q = TEST.questions[current];
    qNum.textContent = "Q" + (current + 1);
    qText.textContent = q.q;
    qPct.textContent = (current + 1) + " / " + TEST.questions.length;
    var pct = Math.round((current / TEST.questions.length) * 100);
    qBar.style.width = pct + "%";
    qBar.parentNode.setAttribute("aria-valuenow", String(pct));

    qOpts.innerHTML = "";
    q.a.forEach(function (o, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "opt" + (answers[current] === i ? " is-picked" : "");
      b.innerHTML = '<span class="opt-i" aria-hidden="true">' + "ABCD".charAt(i) + "</span><span>" + o.t + "</span>";
      b.addEventListener("click", function () { pick(i, b); });
      qOpts.appendChild(b);
    });
    prevBtn.disabled = current === 0;
  }

  function pick(i, btn) {
    if (finished) return;
    answers[current] = i;
    if (btn) btn.classList.add("is-picked");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { advance(); return; }
    qBody.classList.add("is-leaving");
    setTimeout(function () {
      qBody.classList.remove("is-leaving");
      advance();
    }, 130);
  }

  function advance() {
    if (current < TEST.questions.length - 1) {
      current += 1;
      renderQ();
      var card = document.getElementById("quiz");
      var top = card.getBoundingClientRect().top + window.pageYOffset - stickyOffset();
      if (window.pageYOffset > top + 20) window.scrollTo({ top: top, behavior: "smooth" });
    } else {
      qBar.style.width = "100%";
      showResult(winner(), true);
    }
  }

  function prev() {
    if (current === 0) return;
    current -= 1;
    renderQ();
  }

  function factHtml(type) {
    var f = null;
    (TEST.facts || []).forEach(function (x) { if (x.key === type) f = x; });
    if (!f) return "";
    var order = ["a", "b", "c", "d"];
    return order.filter(function (k) { return f[k]; }).map(function (k) {
      return '<div class="fact"><h3>' + f[k][0] + "</h3><p>" + f[k][1] + "</p></div>";
    }).join("");
  }

  function matchHtml(type) {
    var t = TEST.types[type];
    var m = t.match && TEST.types[t.match.key];
    if (!m) return "";
    return '<div class="fact"><h3>찰떡 궁합 · ' + m.emoji + " " + m.name + "</h3><p>" + t.match.why + "</p></div>";
  }

  function showResult(type, fromQuiz) {
    finished = true;
    var t = TEST.types[type];
    var hero = $("resultHero");
    hero.style.setProperty("--r1", t.color[0]);
    hero.style.setProperty("--r2", t.color[1]);
    $("rEmoji").textContent = t.emoji;
    $("rName").textContent = t.name;
    $("rTag").textContent = t.tagline;
    $("rSummary").textContent = t.summary;
    $("rFacts").innerHTML = factHtml(type) + matchHtml(type);
    $("rPoints").innerHTML = t.points.map(function (p) { return "<li>" + p + "</li>"; }).join("");
    $("rCaution").innerHTML = "<h3>" + (TEST.cautionLabel || "조심할 점") + "</h3><p>" + ((TEST.cautionOf && TEST.cautionOf[type]) || "") + "</p>";
    $("rToast").textContent = "";
    show("result");
    resultView.dataset.type = type;

    try { history.replaceState(null, "", location.pathname + "?r=" + type); } catch (e) {}

    if (fromQuiz) track("test_complete", { test: TEST.slug, result_type: type });

    var cardEl = document.getElementById("quiz");
    var top = cardEl.getBoundingClientRect().top + window.pageYOffset - stickyOffset();
    window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
  }

  function start() {
    answers = [];
    current = 0;
    finished = false;
    try { history.replaceState(null, "", location.pathname); } catch (e) {}
    show("step");
    renderQ();
    track("test_start", { test: TEST.slug });
    var top = document.getElementById("quiz").getBoundingClientRect().top + window.pageYOffset - stickyOffset();
    window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
  }

  /* ---------------- 결과 카드 PNG ---------------- */
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function wrap(ctx, text, maxW) {
    var lines = [], line = "";
    for (var i = 0; i < text.length; i++) {
      var ch = text.charAt(i);
      if (ch === "\n") { lines.push(line); line = ""; continue; }
      var test = line + ch;
      if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = ch; }
      else line = test;
    }
    if (line) lines.push(line);
    return lines;
  }

  function drawCard(type) {
    var t = TEST.types[type];
    var W = 1080, H = 1350;
    var c = document.createElement("canvas");
    c.width = W; c.height = H;
    var ctx = c.getContext("2d");
    var fam = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif";

    var g = ctx.createLinearGradient(0, 0, W, H);
    g.addColorStop(0, t.color[0]);
    g.addColorStop(1, t.color[1]);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    var vg = ctx.createLinearGradient(0, 0, 0, H);
    vg.addColorStop(0, "rgba(0,0,0,0.02)");
    vg.addColorStop(0.46, "rgba(0,0,0,0.10)");
    vg.addColorStop(1, "rgba(0,0,0,0.46)");
    ctx.fillStyle = vg;
    ctx.fillRect(0, 0, W, H);

    ctx.globalAlpha = 0.13;
    ctx.fillStyle = "#ffffff";
    ctx.beginPath(); ctx.arc(W - 120, 120, 260, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(70, H - 90, 220, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 1;

    var pad = 84;
    var maxW = W - pad * 2;

    /* 브랜드 알약 */
    ctx.fillStyle = "rgba(255,255,255,.22)";
    roundRect(ctx, pad, pad, 302, 62, 31); ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.font = "800 28px " + fam;
    ctx.textBaseline = "middle";
    ctx.fillText("🧪 심리테스트 상자", pad + 26, pad + 33);

    /* 테스트 이름 */
    ctx.textBaseline = "alphabetic";
    ctx.globalAlpha = 0.86;
    ctx.font = "700 27px " + fam;
    var tname = wrap(ctx, TEST.name, maxW);
    ctx.fillText(tname[0], pad, pad + 128);
    ctx.globalAlpha = 1;

    /* 이모지 */
    ctx.font = "150px " + fam;
    ctx.fillText(t.emoji, pad - 8, pad + 305);

    /* 유형 이름 */
    var y = pad + 400;
    ctx.fillStyle = "#ffffff";
    var size = 76;
    var nameLines = wrap(ctx, t.name, maxW);
    while (nameLines.length > 2 && size > 52) {
      size -= 6;
      ctx.font = "900 " + size + "px " + fam;
      nameLines = wrap(ctx, t.name, maxW);
    }
    ctx.font = "900 " + size + "px " + fam;
    nameLines.forEach(function (ln) { ctx.fillText(ln, pad, y); y += size * 1.2; });

    /* 태그라인 */
    y += 12;
    ctx.globalAlpha = 0.95;
    ctx.font = "700 34px " + fam;
    wrap(ctx, t.tagline, maxW).forEach(function (ln) { ctx.fillText(ln, pad, y); y += 48; });
    ctx.globalAlpha = 1;

    /* 구분선 */
    y += 26;
    ctx.strokeStyle = "rgba(255,255,255,.34)";
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(pad, y); ctx.lineTo(W - pad, y); ctx.stroke();
    y += 58;

    /* 포인트 */
    ctx.font = "600 31px " + fam;
    t.points.forEach(function (p) {
      ctx.globalAlpha = 0.95;
      ctx.fillStyle = "#ffffff";
      ctx.beginPath(); ctx.arc(pad + 8, y - 10, 6, 0, Math.PI * 2); ctx.fill();
      var lines = wrap(ctx, p, maxW - 40);
      lines.forEach(function (ln, i) {
        ctx.fillText(ln, pad + 32, y + i * 44);
      });
      y += lines.length * 44 + 20;
    });

    /* 찰떡 궁합 패널 – 남는 아래 공간을 채운다 */
    var m = t.match && TEST.types[t.match.key];
    if (m && y < 1010) {
      var py = Math.max(y + 26, 968);
      ctx.globalAlpha = 1;
      ctx.fillStyle = "rgba(0,0,0,.16)";
      roundRect(ctx, pad, py, maxW, 196, 30); ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,.32)";
      ctx.lineWidth = 2; ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.globalAlpha = 0.82;
      ctx.font = "800 24px " + fam;
      ctx.fillText("찰떡 궁합", pad + 34, py + 48);
      ctx.globalAlpha = 1;
      ctx.font = "900 38px " + fam;
      ctx.fillText(m.emoji + " " + m.name, pad + 34, py + 100);
      ctx.globalAlpha = 0.94;
      ctx.font = "600 25px " + fam;
      var why = wrap(ctx, t.match.why, maxW - 68);
      why.slice(0, 2).forEach(function (ln, i) { ctx.fillText(ln, pad + 34, py + 140 + i * 32); });
      ctx.globalAlpha = 1;
    }

    /* 하단 */
    ctx.globalAlpha = 0.82;
    ctx.font = "700 26px " + fam;
    ctx.fillText("무료 심리테스트 · test.niceluckydays.com", pad, H - pad);

    return c;
  }

  function slugify(s) {
    return TEST.slug + "-" + (s || "result");
  }

  function saveCard() {
    var type = resultView.dataset.type;
    if (!type) return;
    var canvas = drawCard(type);
    var fname = slugify(type) + ".png";

    var done = function (msg) { $("rToast").textContent = msg; };
    if (canvas.toBlob) {
      canvas.toBlob(function (blob) {
        if (!blob) { done("이미지를 만들지 못했습니다. 화면을 캡처해 주세요."); return; }
        var file = null;
        try { file = new File([blob], fname, { type: "image/png" }); } catch (e) {}
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
          navigator.share({ files: [file], title: TEST.name + " 결과" }).then(function () {
            done("공유 창을 열었습니다."); track("result_save", { test: TEST.slug, result_type: type, mode: "share" });
          }).catch(function () { download(blob, fname); });
          return;
        }
        download(blob, fname);
      }, "image/png");
    } else {
      downloadData(canvas.toDataURL("image/png"), fname);
    }

    function download(blob, name) {
      var url = URL.createObjectURL(blob);
      downloadData(url, name);
      setTimeout(function () { URL.revokeObjectURL(url); }, 8000);
    }
    function downloadData(url, name) {
      var a = document.createElement("a");
      a.href = url; a.download = name;
      document.body.appendChild(a);
      a.click();
      a.remove();
      done("결과 이미지를 저장했습니다. 사진 앱이나 다운로드 폴더를 확인하세요.");
      track("result_save", { test: TEST.slug, result_type: type, mode: "download" });
    }
  }

  function shareLink() {
    var type = resultView.dataset.type;
    if (!type) return;
    var url = location.origin + location.pathname + "?r=" + type;
    var ok = function () {
      $("rToast").textContent = "결과 링크를 복사했습니다. 붙여넣기 해 보세요.";
      track("result_share", { test: TEST.slug, result_type: type });
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(ok).catch(function () { fallback(url); });
    } else if (navigator.share) {
      navigator.share({ title: TEST.name, url: url }).then(ok).catch(function () { fallback(url); });
    } else fallback(url);

    function fallback(u) {
      var ta = document.createElement("textarea");
      ta.value = u; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.top = "-1000px";
      document.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, u.length);
      try { document.execCommand("copy"); ok(); } catch (e) { $("rToast").textContent = u; }
      ta.remove();
    }
  }

  /* ---------------- 이벤트 ---------------- */
  $("quizStartBtn").addEventListener("click", start);
  prevBtn.addEventListener("click", prev);
  $("rSave").addEventListener("click", saveCard);
  $("rShare").addEventListener("click", shareLink);
  $("rRetry").addEventListener("click", function () { start(); });

  /* 깊은 링크 ?r=유형 */
  var m = /[?&]r=([a-z0-9_]+)/i.exec(location.search);
  if (m && TEST.types[m[1]]) {
    showResult(m[1], false);
  } else {
    show("start");
  }
})();
