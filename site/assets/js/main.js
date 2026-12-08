(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var navToggle = document.querySelector(".nav-toggle");
  var navMenu = document.getElementById("nav-menu");
  var ddButton = document.querySelector("[data-dropdown-toggle]");
  var dropdown = ddButton ? document.getElementById(ddButton.getAttribute("aria-controls")) : null;
  var mobileQuery = window.matchMedia("(max-width: 960px)");

  function setMenu(open) {
    if (!navToggle || !navMenu) return;
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    navMenu.setAttribute("data-open", String(open));
  }

  function setDropdown(open) {
    if (!ddButton || !dropdown) return;
    ddButton.setAttribute("aria-expanded", String(open));
    dropdown.hidden = !open;
  }

  function syncMenuForViewport() {
    if (!navMenu) return;
    if (mobileQuery.matches) {
      setMenu(false);
    } else {
      navMenu.removeAttribute("data-open");
      if (navToggle) navToggle.setAttribute("aria-expanded", "false");
    }
    setDropdown(false);
  }

  if (navToggle) {
    navToggle.addEventListener("click", function () {
      setMenu(navToggle.getAttribute("aria-expanded") !== "true");
    });
  }

  if (ddButton) {
    ddButton.addEventListener("click", function (e) {
      e.stopPropagation();
      setDropdown(ddButton.getAttribute("aria-expanded") !== "true");
    });
  }

  document.addEventListener("click", function (e) {
    if (dropdown && !dropdown.hidden && !dropdown.contains(e.target) && e.target !== ddButton) {
      setDropdown(false);
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (dropdown && !dropdown.hidden) {
      setDropdown(false);
      ddButton.focus();
    } else if (navToggle && navToggle.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      navToggle.focus();
    }
  });

  if (navMenu) {
    navMenu.addEventListener("click", function (e) {
      var link = e.target.closest("a");
      if (link && mobileQuery.matches && link.getAttribute("href").indexOf("#") !== -1) setMenu(false);
    });
  }

  if (mobileQuery.addEventListener) {
    mobileQuery.addEventListener("change", syncMenuForViewport);
  } else if (mobileQuery.addListener) {
    mobileQuery.addListener(syncMenuForViewport);
  }
  syncMenuForViewport();

  function onScroll() {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -60px 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  // Tabbed product carousel (WAI-ARIA APG pattern). The active tab's progress
  // animation drives auto-advance, so hover-pause and resume stay in sync.
  var carousel = document.querySelector("[data-carousel]");
  if (carousel) {
    var tabs = [].slice.call(carousel.querySelectorAll('[role="tab"]'));
    var slides = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    var track = carousel.querySelector(".carousel-track");
    var tablist = carousel.querySelector('[role="tablist"]');
    var viewport = carousel.querySelector(".carousel-viewport");
    var toggle = carousel.querySelector("[data-carousel-toggle]");
    var current = 0;

    var setPlaying = function (on) {
      carousel.classList.toggle("is-playing", on);
      toggle.setAttribute("aria-label", on ? "Pause automatic rotation" : "Start automatic rotation");
      viewport.setAttribute("aria-live", on ? "off" : "polite");
    };

    var show = function (index, focusTab) {
      current = (index + tabs.length) % tabs.length;
      tabs.forEach(function (tab, n) {
        var on = n === current;
        tab.setAttribute("aria-selected", String(on));
        tab.tabIndex = on ? 0 : -1;
        tab.classList.remove("is-timing");
        slides[n].inert = !on;
      });
      track.style.setProperty("--i", current);
      void tabs[current].offsetWidth; // restart the progress animation
      tabs[current].classList.add("is-timing");
      var tab = tabs[current];
      if (tablist.scrollWidth > tablist.clientWidth) {
        tablist.scrollTo({ left: tab.offsetLeft - tablist.offsetLeft - 4, behavior: "smooth" });
      }
      if (focusTab) tab.focus();
    };

    var stopAndShow = function (index, focusTab) {
      setPlaying(false);
      show(index, focusTab);
    };

    tabs.forEach(function (tab, n) {
      tab.addEventListener("click", function () { stopAndShow(n); });
    });
    tablist.addEventListener("keydown", function (e) {
      var keys = { ArrowRight: current + 1, ArrowLeft: current - 1, Home: 0, End: tabs.length - 1 };
      if (!(e.key in keys)) return;
      e.preventDefault();
      stopAndShow(keys[e.key], true);
    });
    carousel.querySelector("[data-carousel-prev]").addEventListener("click", function () { stopAndShow(current - 1); });
    carousel.querySelector("[data-carousel-next]").addEventListener("click", function () { stopAndShow(current + 1); });
    toggle.addEventListener("click", function () {
      setPlaying(!carousel.classList.contains("is-playing"));
    });

    // Keyboard focus inside the carousel stops rotation until the user restarts it.
    carousel.addEventListener("focusin", function (e) {
      if (e.target !== toggle) setPlaying(false);
    });
    carousel.addEventListener("mouseenter", function () { carousel.classList.add("is-hovered"); });
    carousel.addEventListener("mouseleave", function () { carousel.classList.remove("is-hovered"); });
    carousel.addEventListener("animationend", function (e) {
      if (e.target.classList.contains("ct-progress") && carousel.classList.contains("is-playing")) show(current + 1);
    });

    setPlaying(!window.matchMedia("(prefers-reduced-motion: reduce)").matches);
    show(0);
  }
})();
