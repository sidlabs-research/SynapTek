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
})();
