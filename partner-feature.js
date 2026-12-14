/* 공식 기본 채널 소재. 2026년 12월 28일 0시(한국) 종료. */
(() => {
  "use strict";
  const media = {"site": "test", "title": "쌤소나이트 ENWRAP 캐리어", "primary": "<a href=\"https://link.coupang.com/a/js7fdQBOvI\" target=\"_blank\" referrerpolicy=\"unsafe-url\"><img src=\"https://img4c.coupangcdn.com/image/affiliate/banner/5078d731ade7019fdef58f788b7b669a@2x.jpg\" alt=\"쌤소나이트 ENWRAP 확장형 PC 캐리어 20인치 25인치 28인치\" width=\"120\" height=\"240\"></a>", "small": null, "tip": "기내 반입용이라면 20인치 옵션부터 확인하세요. 바퀴와 손잡이를 포함한 크기를 항공사 규정과 비교하세요."};
  const start = Date.parse("2026-12-14T00:00:00+09:00");
  const end = Date.parse("2026-12-28T00:00:00+09:00");
  const active = () => Date.now() >= start && Date.now() < end;
  const slot = document.getElementById("nld-partner");
  if (!slot || !active() || slot.childElementCount) return;
  const el = (tag, cls, parent, text) => {
    const n = document.createElement(tag);
    n.className = cls;
    if (text) n.textContent = text;
    parent.appendChild(n);
    return n;
  };
  const notice = el("div", "nld-disclosure", slot);
  notice.setAttribute("role", "img");
  notice.setAttribute("aria-label", "이 게시물은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.");
  for (let i=0; i<3; i++) el("span", "", notice);
  const body = el("div", media.small ? "nld-category" : "nld-product", slot);
  const summary = el("div", "nld-caption", body);
  el("span","nld-tag",summary,"광고 · 쿠팡");
  el("strong","nld-title",summary,media.title);
  if (media.tip) el("p","nld-tip",summary,media.tip);
  const frame = el("div","nld-art",body);
  const wide = matchMedia("(min-width: 790px)");
  let ready = false, loaded = false, seen = false, opened = false;
  let last = "", observer;
  function event(name) {
    if (!active() || slot.hidden || typeof window.gtag !== "function") return;
    try {
      window.gtag("event",name,{
        partner_site: media.site, partner_placement: media.small ? "category" : "product",
        page_location: location.origin+location.pathname
      });
    } catch (_) {}
  }
  function view() {
    if (seen || slot.hidden || document.hidden || !active()) return;
    seen=true;
    event("nld_banner_view");
  }
  function record() {
    if (opened || slot.hidden || !active()) return;
    view();
    opened=true;
    event("nld_banner_open");
  }
  function sync() {
    const styled = getComputedStyle(notice).getPropertyValue("--u");
    slot.hidden = !(active() && ready && loaded && styled);
    if (!active()) {
      if (observer) observer.disconnect();
      frame.replaceChildren();
    }
  }
  function render() {
    if (!active()) return sync();
    const raw = media.small && !wide.matches ? media.small : media.primary;
    if (raw===last) return sync();
    last=raw;
    loaded=false;
    slot.hidden=true;
    const tmpl=document.createElement("template");
    tmpl.innerHTML=raw;
    const link=tmpl.content.querySelector("a");
    const img=tmpl.content.querySelector("img");
    if (!link || !img) return;
    if (!img.alt) link.setAttribute("aria-label",media.title+" · 쿠팡에서 보기 (새 창)");
    img.addEventListener("load",()=>{
      if (frame.contains(img)) {loaded=img.naturalWidth>0;sync();}
    });
    img.addEventListener("error",()=>{
      if (frame.contains(img)) {loaded=false;sync();}
    });
    link.addEventListener("click",record);
    link.addEventListener("auxclick", e=>{if (e.button===1) record();});
    frame.replaceChildren(link);
    if (img.complete && img.naturalWidth>0) {loaded=true;sync();}
  }
  if ("IntersectionObserver" in window) {
    observer=new IntersectionObserver(entries=>{
      if (entries.some(e=>e.isIntersecting && e.intersectionRatio>=0.5)) view();
    },{threshold:[0.5]});
    observer.observe(frame);
  }
  const disclosure=new Image();
  disclosure.onload=()=>{
    ready=disclosure.naturalWidth===1748 && disclosure.naturalHeight===72;
    if (ready) render();
  };
  disclosure.src="reading-disclosure.png";
  window.addEventListener("load",sync);
  window.addEventListener("pageshow",sync);
  document.addEventListener("visibilitychange",sync);
  if (media.small && wide.addEventListener) wide.addEventListener("change",()=>{if (ready) render();});
  setTimeout(sync,end-Date.now()+5);
})();
