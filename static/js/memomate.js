/* =================================================================
   memomate.js – interactions for /ChatbotContraception
   Vanilla JavaScript, no framework. Each feature is a small init
   function that exits quietly if its section is not on the page.
   ================================================================= */
(function () {
  "use strict";

  document.documentElement.classList.add("js");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* ---------------------------------------------------------------
     1. Navigation: sticky style, mobile menu, active section
     --------------------------------------------------------------- */
  function initNav() {
    var nav = $("[data-nav]");
    if (!nav) return;
    var toggle = $("[data-nav-toggle]", nav);
    var links = $$("[data-nav-link]", nav);

    function onScroll() { nav.classList.toggle("is-scrolled", window.scrollY > 8); }
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      $(".sr-only", toggle).textContent = open ? "Close menu" : "Open menu";
    }
    toggle.addEventListener("click", function () { setOpen(!nav.classList.contains("is-open")); });
    links.forEach(function (a) { a.addEventListener("click", function () { setOpen(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setOpen(false); });

    // Highlight the menu item of the section currently in view
    var sections = links.map(function (a) { return document.getElementById(a.hash.slice(1)); }).filter(Boolean);
    if (!("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle("is-active", a.hash === "#" + entry.target.id); });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { io.observe(s); });
  }

  /* ---------------------------------------------------------------
     2. Hero chat: LINE-style conversation that plays once
        (ตัวอย่างบทสนทนาเพื่อการสาธิต)
     --------------------------------------------------------------- */
  var CHAT_SCRIPT = [
    { from: "user", text: "ลืมกินยาคุมไป 1 เม็ด ต้องทำยังไงคะ", time: "20:14" },
    { from: "bot", text: "สำหรับยาคุมชนิดฮอร์โมนรวม ให้กินเม็ดที่ลืมทันทีที่นึกได้ แล้วกินเม็ดถัดไปตามเวลาเดิม แม้จะต้องกิน 2 เม็ดในวันเดียวกันก็ได้ค่ะ",
      cite: "WHO Family Planning Handbook, 2022", time: "20:14" },
    { from: "user", text: "แล้วต้องใช้ถุงยางเพิ่มไหมคะ", time: "20:15" },
    { from: "bot", text: "ถ้าลืมเพียง 1–2 เม็ด ไม่จำเป็นต้องใช้วิธีสำรองค่ะ แต่ยาคุมป้องกันโรคติดต่อทางเพศสัมพันธ์ไม่ได้ ถุงยางอนามัยจึงยังช่วยปกป้องคุณได้",
      cite: "WHO Family Planning Handbook, 2022", time: "20:15" }
  ];

  function initChat() {
    var body = $("[data-chat]");
    if (!body) return;
    var replay = $("[data-chat-replay]");
    var logo = ($(".chat__avatar") || {}).src || "";
    var timers = [];

    function el(tag, cls, text) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text) n.textContent = text;
      return n;
    }
    function bubble(msg) {
      var row = el("div", "msg msg--" + msg.from);
      if (msg.from === "bot") {
        var av = el("img"); av.src = logo; av.alt = ""; row.appendChild(av);
      }
      var p = el("p", null, msg.text);
      if (msg.cite) {
        p.appendChild(document.createElement("br"));
        p.appendChild(el("span", "cite", "อ้างอิง: " + msg.cite));
      }
      row.appendChild(p);
      row.appendChild(el("time", null, msg.time));
      return row;
    }
    function typing() {
      var row = el("div", "msg msg--bot msg--typing");
      var av = el("img"); av.src = logo; av.alt = ""; row.appendChild(av);
      var p = el("p"); p.setAttribute("aria-label", "Memomate is typing");
      p.appendChild(el("i")); p.appendChild(el("i")); p.appendChild(el("i"));
      row.appendChild(p);
      return row;
    }
    function clear() {
      timers.forEach(clearTimeout); timers = [];
      $$(".msg", body).forEach(function (n) { n.remove(); });
    }
    function play() {
      clear();
      if (reduceMotion) { CHAT_SCRIPT.forEach(function (m) { body.appendChild(bubble(m)); }); return; }
      var t = 500;
      CHAT_SCRIPT.forEach(function (m) {
        if (m.from === "bot") {
          var dots;
          timers.push(setTimeout(function () { dots = typing(); body.appendChild(dots); }, t));
          t += 1300;
          timers.push(setTimeout(function () { if (dots) dots.remove(); body.appendChild(bubble(m)); }, t));
          t += 1100;
        } else {
          timers.push(setTimeout(function () { body.appendChild(bubble(m)); }, t));
          t += 900;
        }
      });
    }
    play();
    if (replay) replay.addEventListener("click", play);
  }

  /* ---------------------------------------------------------------
     3. Interactive architecture diagram
     --------------------------------------------------------------- */
  function initArchitecture() {
    var nodes = $$("[data-arch-node]");
    if (!nodes.length) return;
    var details = $$("[data-arch-detail]");
    var playBtn = $("[data-arch-play]");
    var playLabel = $("[data-arch-play-label]");
    var current = 0, timer = null;

    function select(i, pulse) {
      current = (i + nodes.length) % nodes.length;
      nodes.forEach(function (n, k) {
        var on = k === current;
        n.classList.toggle("is-active", on);
        n.setAttribute("aria-pressed", String(on));
        if (on && pulse) { n.classList.remove("is-pulse"); void n.offsetWidth; n.classList.add("is-pulse"); }
      });
      details.forEach(function (d, k) { d.hidden = k !== current; });
    }
    function stop() {
      clearInterval(timer); timer = null;
      if (playLabel) playLabel.textContent = "Play the flow";
    }
    function play() {
      if (timer) { stop(); return; }
      select(0, true);
      if (playLabel) playLabel.textContent = "Stop";
      timer = setInterval(function () {
        if (current >= nodes.length - 1) { stop(); return; }
        select(current + 1, true);
      }, reduceMotion ? 2000 : 1300);
    }

    nodes.forEach(function (n, i) { n.addEventListener("click", function () { stop(); select(i, true); }); });
    var prev = $("[data-arch-prev]"), next = $("[data-arch-next]");
    if (prev) prev.addEventListener("click", function () { stop(); select(current - 1, true); });
    if (next) next.addEventListener("click", function () { stop(); select(current + 1, true); });
    if (playBtn) playBtn.addEventListener("click", play);
  }

  /* ---------------------------------------------------------------
     4. Menstrual cycle dashboard (DEMO DATA ONLY)
        Calendar method: ovulation ≈ next period − 14 days
        Fertile window = ovulation − 5 … ovulation + 1
        Highest risk   = ovulation − 2 … ovulation
     --------------------------------------------------------------- */
  function initDashboard() {
    var root = $("[data-dash]");
    if (!root) return;
    var DAY = 86400000;
    var periodLen = parseInt(root.dataset.period, 10) || 5;
    var cycle = parseInt(root.dataset.cycle, 10) || 28;
    var today = startOfDay(new Date());
    var lmp = addDays(today, -(parseInt(root.dataset.lmpDaysAgo, 10) || 12));
    var view = new Date(today.getFullYear(), today.getMonth(), 1);
    var selected = null;

    var daysEl = $("[data-cal-days]", root);
    var monthEl = $("[data-cal-month]", root);
    var infoEl = $("[data-cal-info]", root);
    var fmtLong = new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "short", year: "numeric" });
    var fmtShort = new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "short" });
    var fmtMonth = new Intl.DateTimeFormat("en-GB", { month: "long", year: "numeric" });

    function startOfDay(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
    function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
    function diff(a, b) { return Math.round((startOfDay(a) - startOfDay(b)) / DAY); }
    function same(a, b) { return diff(a, b) === 0; }

    // Classify a date relative to the demo cycles (handles past and future cycles)
    function classify(date) {
      var d = diff(date, lmp);
      var k = Math.floor(d / cycle);                // which cycle the date belongs to
      var start = addDays(lmp, k * cycle);          // first day of that cycle
      var pos = diff(date, start);                  // day index inside cycle (0-based)
      var ov = cycle - 14;                          // ovulation day index
      var types = [];
      if (pos < periodLen) types.push(k === 0 ? "period" : (k > 0 ? "predicted" : "period"));
      if (pos === ov) types.push("ovulation");
      else if (pos >= ov - 2 && pos < ov) types.push("risk");
      else if (pos >= ov - 5 && pos <= ov + 1) types.push("fertile");
      return types;
    }

    var LABELS = {
      period: "Period (recorded, demo)",
      predicted: "Predicted period",
      ovulation: "Estimated ovulation day",
      risk: "Highest pregnancy risk (fertile window)",
      fertile: "Fertile window"
    };

    function render() {
      monthEl.textContent = fmtMonth.format(view);
      daysEl.innerHTML = "";
      var first = new Date(view.getFullYear(), view.getMonth(), 1);
      var startGrid = addDays(first, -first.getDay());
      for (var i = 0; i < 42; i++) {
        var date = addDays(startGrid, i);
        var inMonth = date.getMonth() === view.getMonth();
        if (i >= 35 && !inMonth && date.getDay() === 0) break;   // drop an empty last row
        var b = document.createElement("button");
        b.type = "button";
        b.className = "day";
        b.textContent = date.getDate();
        b.dataset.date = date.toISOString();
        b.setAttribute("role", "gridcell");
        var types = classify(date);
        types.forEach(function (t) { b.classList.add("day--" + t); });
        if (!inMonth) b.classList.add("day--out");
        if (same(date, today)) b.classList.add("day--today");
        if (selected && same(date, selected)) b.classList.add("is-selected");
        var label = fmtLong.format(date) + (types.length ? ": " + types.map(function (t) { return LABELS[t]; }).join(", ") : "") + (same(date, today) ? " (today)" : "");
        b.setAttribute("aria-label", label);
        daysEl.appendChild(b);
      }
      renderStats();
    }

    function renderStats() {
      var next = addDays(lmp, cycle);
      var ov = addDays(next, -14);
      var set = function (key, val) { var n = $('[data-stat="' + key + '"]', root); if (n) n.textContent = val; };
      set("lmp", fmtLong.format(lmp));
      set("cycle", cycle + " days");
      set("next", fmtLong.format(next));
      var inDays = diff(next, today);
      set("next-in", inDays > 0 ? "in " + inDays + " days (demo estimate)" : "due now (demo estimate)");
      set("ovulation", fmtLong.format(ov));
      set("fertile", fmtShort.format(addDays(ov, -5)) + " – " + fmtShort.format(addDays(ov, 1)));
      set("risk", fmtShort.format(addDays(ov, -2)) + " – " + fmtShort.format(ov));
    }

    daysEl.addEventListener("click", function (e) {
      var b = e.target.closest(".day");
      if (!b) return;
      selected = new Date(b.dataset.date);
      var types = classify(selected);
      var text = types.length ? types.map(function (t) { return LABELS[t]; }).join(", ") : "No special marker on this day";
      infoEl.innerHTML = "";
      var s = document.createElement("strong"); s.textContent = fmtLong.format(selected) + ": ";
      infoEl.appendChild(s);
      infoEl.appendChild(document.createTextNode(text + ". Demo data only."));
      $$(".day", daysEl).forEach(function (d) { d.classList.toggle("is-selected", d === b); });
    });

    $("[data-cal-prev]", root).addEventListener("click", function () { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); render(); });
    $("[data-cal-next]", root).addEventListener("click", function () { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); render(); });

    $$("[data-cycle-option]", root).forEach(function (btn) {
      btn.addEventListener("click", function () {
        cycle = parseInt(btn.dataset.cycleOption, 10);
        $$("[data-cycle-option]", root).forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", String(on));
        });
        render();
      });
    });

    render();
  }

  /* ---------------------------------------------------------------
     5. Evaluation framework filter
     --------------------------------------------------------------- */
  function initEvaluation() {
    var filters = $$("[data-eval-filter]");
    if (!filters.length) return;
    var metrics = $$("[data-eval-target]");
    filters.forEach(function (f) {
      f.addEventListener("click", function () {
        var key = f.dataset.evalFilter;
        filters.forEach(function (o) { var on = o === f; o.classList.toggle("is-active", on); o.setAttribute("aria-pressed", String(on)); });
        metrics.forEach(function (m) {
          var match = key === "all" || m.dataset.evalTarget === key;
          m.classList.toggle("is-dim", !match);
        });
      });
    });
  }

  /* ---------------------------------------------------------------
     6. Gallery lightbox
     --------------------------------------------------------------- */
  function initLightbox() {
    var box = $("[data-lightbox]");
    var items = $$("[data-lightbox-index]");
    if (!box || !items.length) return;
    var img = $("[data-lightbox-img]", box);
    var title = $("[data-lightbox-title]", box);
    var cap = $("[data-lightbox-caption]", box);
    var count = $("[data-lightbox-count]", box);
    var closeBtn = $(".lightbox__close", box);
    var index = 0, lastFocus = null;

    function show(i) {
      index = (i + items.length) % items.length;
      var it = items[index];
      img.src = it.dataset.src;
      img.alt = it.dataset.title;
      title.textContent = it.dataset.title;
      cap.textContent = it.dataset.caption;
      count.textContent = (index + 1) + " / " + items.length;
    }
    function open(i) {
      lastFocus = document.activeElement;
      show(i);
      box.hidden = false;
      document.body.classList.add("is-locked");
      closeBtn.focus();
    }
    function close() {
      box.hidden = true;
      document.body.classList.remove("is-locked");
      if (lastFocus) lastFocus.focus();
    }

    items.forEach(function (it, i) { it.addEventListener("click", function () { open(i); }); });
    $$("[data-lightbox-close]", box).forEach(function (b) { b.addEventListener("click", close); });
    $("[data-lightbox-prev]", box).addEventListener("click", function () { show(index - 1); });
    $("[data-lightbox-next]", box).addEventListener("click", function () { show(index + 1); });
    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") show(index - 1);
      else if (e.key === "ArrowRight") show(index + 1);
      else if (e.key === "Tab") {           // keep focus inside the dialog
        var f = $$("button", box).filter(function (b) { return b.offsetParent !== null; });
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------------------------------------------------------------
     7. Scroll reveal
     --------------------------------------------------------------- */
  function initReveal() {
    var els = $$(".reveal");
    if (!els.length) return;
    if (reduceMotion || !("IntersectionObserver" in window)) { els.forEach(function (e) { e.classList.add("is-in"); }); return; }
    // stagger items that share a parent
    els.forEach(function (e) {
      var sibs = $$(":scope > .reveal", e.parentElement);
      var i = sibs.indexOf(e);
      if (i > 0) e.style.setProperty("--d", Math.min(i, 6) * 0.07 + "s");
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("is-in"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------------------------------------------------------------
     8. Back to top
     --------------------------------------------------------------- */
  function initToTop() {
    var btn = $("[data-to-top]");
    if (!btn) return;
    function onScroll() { btn.hidden = window.scrollY < 700; }
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
      var brand = $(".brand");
      if (brand) brand.focus({ preventScroll: true });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initNav();
    initChat();
    initArchitecture();
    initDashboard();
    initEvaluation();
    initLightbox();
    initReveal();
    initToTop();
  });
})();
