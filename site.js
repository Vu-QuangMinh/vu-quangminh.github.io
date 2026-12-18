// Rolling Bears: small bits of life. Characters bob, hop on hover, squash on click and lean toward the mouse;
// sections slide in as they scroll into view; band backgrounds drift a little (parallax).
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // reveal on scroll
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.15 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // line-up: after the pop-in, idle bob; click = squash + little jump
  var actors = document.querySelectorAll(".actor");
  actors.forEach(function (a) {
    a.addEventListener("animationend", function (ev) {
      if (ev.animationName === "pop" || ev.animationName === "hop" || ev.animationName === "squash") {
        a.classList.remove("squash");
        a.classList.add("idle");
      }
    });
    a.addEventListener("mouseenter", function () { a.classList.remove("idle"); });
    a.addEventListener("click", function () {
      a.classList.remove("idle"); a.classList.remove("squash"); void a.offsetWidth; a.classList.add("squash");
    });
  });

  if (reduce) return;
  // the line-up leans toward the mouse (bears move most)
  var lineup = document.querySelector(".lineup");
  if (lineup) {
    var tx = 0, ty = 0, cx = 0, cy = 0;
    window.addEventListener("mousemove", function (e) {
      tx = (e.clientX / window.innerWidth - 0.5) * 2;
      ty = (e.clientY / window.innerHeight - 0.5) * 2;
    });
    (function tick() {
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      actors.forEach(function (a) {
        var d = parseFloat(a.dataset.depth || "1");
        a.style.marginLeft = (cx * d * 10) + "px";
        a.style.marginBottom = (-cy * d * 4) + "px";
      });
      requestAnimationFrame(tick);
    })();
  }

  // band backgrounds drift slower than the page
  var bands = document.querySelectorAll(".band");
  function para() {
    var h = window.innerHeight;
    bands.forEach(function (b) {
      var r = b.getBoundingClientRect();
      if (r.bottom > 0 && r.top < h) b.style.setProperty("--py", ((r.top + r.height / 2 - h / 2) * -0.12).toFixed(1));
    });
  }
  window.addEventListener("scroll", para, { passive: true });
  para();
})();
