/* Arunachal Pradesh microsite: small, dependency-free interactions */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 1. Media: use the local file in images/ if it exists, else the stock photo in data-stock */
  $$(".media[data-src], .media[data-stock]").forEach(function (el) {
    var tries = [el.getAttribute("data-src"), el.getAttribute("data-stock")].filter(Boolean);
    var next = function () {
      var url = tries.shift();
      if (!url) return;
      var img = new Image();
      img.onload = function () {
        el.style.backgroundImage = "url('" + url + "')";
        el.classList.add("is-loaded");
      };
      img.onerror = next;
      img.src = url;
    };
    next();
  });

  /* 2. Header: solid on scroll, mobile menu */
  var header = $(".site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 40); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    var toggle = $(".nav-toggle", header);
    if (toggle) {
      toggle.addEventListener("click", function () {
        var open = header.classList.toggle("nav-open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
  }

  /* 3. The fork: split section that expands into Circuits or Plan */
  var fork = $(".fork");
  if (fork) {
    var hits = $$(".fork__hit", fork);
    var drawers = $$(".fork__drawer", fork);

    var openFork = function (key, scroll) {
      if (fork.getAttribute("data-open") === key) {
        if (scroll) scrollToEl($("#drawer-" + key));
        return;
      }
      fork.setAttribute("data-open", key);
      hits.forEach(function (b) {
        var isKey = b.getAttribute("data-target") === key;
        b.setAttribute("aria-expanded", isKey ? "true" : "false");
      });
      drawers.forEach(function (d) {
        var show = d.id === "drawer-" + key;
        if (show) {
          d.hidden = false;
          d.classList.add("is-entering");
          requestAnimationFrame(function () {
            requestAnimationFrame(function () { d.classList.remove("is-entering"); });
          });
        } else {
          d.hidden = true;
        }
      });
      if (scroll) setTimeout(function () { scrollToEl($("#drawer-" + key)); }, reduceMotion ? 0 : 650);
    };

    var closeFork = function () {
      fork.removeAttribute("data-open");
      hits.forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
      drawers.forEach(function (d) { d.hidden = true; });
      scrollToEl(fork);
    };

    hits.forEach(function (b) {
      b.addEventListener("click", function () { openFork(b.getAttribute("data-target"), true); });
    });
    $$(".fork__close", fork).forEach(function (b) { b.addEventListener("click", closeFork); });

    // Links to #circuits / #plan (hero buttons, deep links) open that side
    $$('a[href="#circuits"], a[href="#plan"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        openFork(a.getAttribute("href").slice(1), true);
      });
    });
    var h = (location.hash || "").replace("#", "");
    if (h === "circuits" || h === "plan") openFork(h, true);
  }

  function scrollToEl(el) {
    if (!el) return;
    var offset = header ? header.offsetHeight : 0;
    var y = el.getBoundingClientRect().top + window.scrollY - offset;
    window.scrollTo({ top: y, behavior: reduceMotion ? "auto" : "smooth" });
  }

  /* 4. Carousel arrows */
  $$("[data-rail]").forEach(function (nav) {
    var rail = document.getElementById(nav.getAttribute("data-rail"));
    if (!rail) return;
    var step = function (dir) { rail.scrollBy({ left: dir * (rail.clientWidth * 0.8), behavior: "smooth" }); };
    $(".rail-prev", nav).addEventListener("click", function () { step(-1); });
    $(".rail-next", nav).addEventListener("click", function () { step(1); });
  });

  /* 5. Single-choice button groups (chapters, months, pins, stops) */
  $$("[data-choice-group]").forEach(function (group) {
    var items = $$("[data-choice]", group);
    items.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var val = btn.getAttribute("data-choice");
        items.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-choice") === val ? "true" : "false"); });
        var out = group.getAttribute("data-output");
        if (out) {
          var target = document.getElementById(out);
          if (target) target.textContent = btn.getAttribute("data-label") || val;
        }
        var numOut = document.getElementById(group.getAttribute("data-output-num") || "");
        if (numOut && btn.getAttribute("data-num")) numOut.textContent = btn.getAttribute("data-num");
        var sync = document.getElementById(group.getAttribute("data-sync") || "");
        if (sync) $$("[data-item]", sync).forEach(function (it) { it.classList.toggle("is-active", it.getAttribute("data-item") === val); });
      });
    });
  });

  /* 6. Filter chips: show cards whose data-cat matches */
  $$("[data-filter]").forEach(function (bar) {
    var grid = document.getElementById(bar.getAttribute("data-filter"));
    var chips = $$(".chip[data-value]", bar);
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var v = chip.getAttribute("data-value");
        chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
        $$("[data-cat]", grid).forEach(function (card) {
          card.classList.toggle("is-hidden", v !== "all" && card.getAttribute("data-cat") !== v);
        });
      });
    });
  });

  /* 7. Tabs */
  $$("[role='tablist']").forEach(function (list) {
    var tabs = $$("[role='tab']", list);
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute("aria-selected", on ? "true" : "false");
          var panel = document.getElementById(t.getAttribute("aria-controls"));
          if (panel) panel.hidden = !on;
        });
      });
    });
  });

  /* 8. Reveal on scroll */
  var reveals = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* 9. Watch the Series: YouTube player loads only when played */
  $$("[data-series]").forEach(function (box) {
    var yt = $(".yt", box);
    var title = $(".series__title", box), channel = $(".series__channel", box), link = $(".series__link", box);
    var items = $$("[data-video]", box);
    var load = function (id) {
      yt.innerHTML = '<iframe src="https://www.youtube.com/embed/' + id + '?autoplay=1&rel=0&playsinline=1" referrerpolicy="strict-origin-when-cross-origin" title="' +
        (title ? title.textContent.replace(/"/g, "&quot;") : "Video") + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    };
    $(".yt__play", box).addEventListener("click", function () { load(yt.getAttribute("data-current")); });
    items.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-video");
        items.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        yt.setAttribute("data-current", id);
        if (title) title.textContent = btn.getAttribute("data-title");
        if (channel) channel.textContent = btn.getAttribute("data-channel");
        if (link) link.href = "https://www.youtube.com/watch?v=" + id;
        load(id);
      });
    });
  });

  /* 10. Hero video pause */
  $$(".hero__pause").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.closest(".hero").querySelector("video");
      var paused = b.getAttribute("aria-pressed") === "true";
      if (v) { if (paused) v.play(); else v.pause(); }
      b.setAttribute("aria-pressed", paused ? "false" : "true");
      b.setAttribute("aria-label", paused ? "Pause background video" : "Play background video");
    });
  });

  /* 11. Footer year */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
