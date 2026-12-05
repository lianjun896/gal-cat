/* 导航吸顶、移动端菜单、滚动出现、图片灯箱 */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  var nav = document.getElementById("nav");
  var toggle = document.getElementById("navToggle");
  var links = document.getElementById("navLinks");

  // 滚动后给导航加实底
  var onScroll = function () {
    if (!nav) return;
    if (window.scrollY > 24) nav.classList.add("is-stuck");
    else nav.classList.remove("is-stuck");
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // 移动端菜单
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        links.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  // 滚动出现：不支持 IntersectionObserver 就直接显示，绝不留空白
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("is-in");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
    // 兜底：万一观察器没触发（老浏览器、打印、截图），1.5 秒后全部显示
    window.setTimeout(function () {
      items.forEach(function (el) { el.classList.add("is-in"); });
    }, 1500);
  } else {
    items.forEach(function (el) { el.classList.add("is-in"); });
  }

  // 灯箱
  var box = document.getElementById("lightbox");
  var boxImg = document.getElementById("lightboxImg");
  var closeBtn = document.getElementById("lightboxClose");

  function openBox(src, alt) {
    if (!box || !boxImg) return;
    boxImg.src = src;
    boxImg.alt = alt || "";
    box.hidden = false;
    document.body.style.overflow = "hidden";
  }
  function closeBox() {
    if (!box) return;
    box.hidden = true;
    if (boxImg) boxImg.src = "";
    document.body.style.overflow = "";
  }

  document.querySelectorAll(".shot").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var img = btn.querySelector("img");
      openBox(btn.getAttribute("data-full"), img ? img.alt : "");
    });
  });

  if (box) {
    box.addEventListener("click", function (e) {
      if (e.target === box) closeBox();
    });
    if (closeBtn) closeBtn.addEventListener("click", closeBox);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !box.hidden) closeBox();
    });
  }
})();