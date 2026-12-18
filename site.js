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

  // the bears roll back and forth across the hero; the turn matches the distance, like a real ball
  var roller = document.querySelector(".bearball .roller"), shadow = document.querySelector(".bearball .shadow");
  if (roller) {
    var t0 = performance.now(), speed = 1;
    roller.addEventListener("mouseenter", function () { speed = 2.2; });
    roller.addEventListener("mouseleave", function () { speed = 1; });
    var phase = 0, last = t0;
    (function rollTick(now) {
      phase += (now - last) / 1000 * speed * 0.55; last = now;
      var r = roller.offsetWidth / 2 || 160;
      var span = Math.max(0, Math.min(window.innerWidth / 2 - r - 16, 460));
      var x = Math.sin(phase) * span;
      var hop = Math.abs(Math.sin(phase * 4)) * 6;
      roller.style.transform = "translate(" + x.toFixed(1) + "px," + (-hop).toFixed(1) + "px) rotate(" + (x / r * 57.3).toFixed(1) + "deg)";
      if (shadow) shadow.style.transform = "translateX(" + x.toFixed(1) + "px) scaleX(" + (1 - hop / 40).toFixed(3) + ")";
      requestAnimationFrame(rollTick);
    })(t0);
  }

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

// The Traveler band: the ship flies like the old Nokia snake (straight runs, rounded 90-degree turns), the
// scorpion follows its exact path a moment behind, and both wrap around the band's edges (out one side, in the other).
(function () {
  const ship = document.querySelector('.peek[src*="tr_ship"]');
  const scorp = document.querySelector('.peek[src*="tr_scorpion"]');
  if (!ship || !scorp) return;
  const band = ship.closest('.band');
  if (!band) return;
  band.appendChild(ship); band.appendChild(scorp);
  ship.classList.add('chaser', 'ship'); scorp.classList.add('chaser', 'scorp');
  const SHIP_BASE = Math.PI, SCORP_BASE = -Math.PI / 2;   // which way each picture's nose points
  const DELAY = 1.1;                                        // seconds the scorpion is behind
  let W = 0, H = 0, M = 90;
  const size = () => { W = band.clientWidth; H = band.clientHeight; M = 90; };
  size(); addEventListener('resize', size);
  let x = W * 0.3, y = H * 0.4, ang = 0, want = 0, turnIn = 1.5, t = 0, last = 0, on = true;
  const trail = [];   // {t, x, y}
  const wrap = () => {
    if (x > W + M) { x = -M; trail.push(null); } else if (x < -M) { x = W + M; trail.push(null); }
    if (y > H + M) { y = -M; trail.push(null); } else if (y < -M) { y = H + M; trail.push(null); }
  };
  const at = (tt) => {   // the ship's position at time tt (walks the trail), plus the heading there
    let a = null, b = null;
    for (let i = trail.length - 1; i > 0; i--) {
      const p = trail[i], q = trail[i - 1];
      if (p && q && q.t <= tt && p.t >= tt) { a = q; b = p; break; }
    }
    if (!a) return null;
    const k = (tt - a.t) / Math.max(1e-6, b.t - a.t);
    return { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k, ang: Math.atan2(b.y - a.y, b.x - a.x) };
  };
  let sAng = 0;
  const place = (el, px, py, a, base) => {
    el.style.transform = `translate(${px - el.offsetWidth / 2}px, ${py - el.offsetHeight / 2}px) rotate(${a - base}rad)`;
  };
  new IntersectionObserver((es) => { on = es[0].isIntersecting; }).observe(band);
  const step = (now) => {
    requestAnimationFrame(step);
    const dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
    if (!on || !dt) return;
    t += dt;
    turnIn -= dt;
    if (turnIn <= 0) { want += (Math.random() < 0.5 ? 1 : -1) * Math.PI / 2; turnIn = 0.9 + Math.random() * 1.6; }
    ang += Math.max(-dt * 5, Math.min(dt * 5, want - ang));         // rounded corners
    const v = Math.max(150, W * 0.16);
    x += Math.cos(ang) * v * dt; y += Math.sin(ang) * v * dt;
    trail.push({ t, x, y }); wrap();
    while (trail.length > 400) trail.shift();
    place(ship, x, y, ang, SHIP_BASE);
    const p = at(t - DELAY);
    if (p) {
      let d = p.ang - sAng; d = Math.atan2(Math.sin(d), Math.cos(d)); sAng += d * Math.min(1, dt * 8);
      scorp.style.opacity = 1; place(scorp, p.x, p.y, sAng, SCORP_BASE);
    } else if (t < DELAY + 0.1) { scorp.style.opacity = 0; }
  };
  requestAnimationFrame(step);
})();
