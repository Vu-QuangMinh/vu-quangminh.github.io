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

// The Traveler band: the player ship hovers, zips to a new spot now and then, aims and fires short bursts straight
// off its nose. Shots bounce ONCE off the box's edge or the game screen (with sparks) and die in sparks on the next hit.
(function () {
  const ship = document.querySelector('.peek[src*="tr_ship"]');
  if (!ship) return;
  const box = ship.closest('.inner') || ship.closest('.band');   // flies over the screen, under the words
  if (!box) return;
  const frame = box.querySelector('.screen, .phone');
  box.appendChild(ship);
  ship.classList.add('chaser', 'ship');
  const BASE = Math.PI;   // the picture's nose points left
  const SPEED = 820, NOSE = 50;
  let W = 0, H = 0, R = null;   // R = the game screen's rect inside the box
  const size = () => {
    W = box.clientWidth; H = box.clientHeight;
    if (frame) {
      const b = box.getBoundingClientRect(), f = frame.getBoundingClientRect();
      R = { l: f.left - b.left, t: f.top - b.top, r: f.right - b.left, b: f.bottom - b.top };
    }
  };
  size(); addEventListener('resize', size); setTimeout(size, 1500);
  const rnd = (a, b) => a + Math.random() * (b - a);
  const inR = (x, y, pad) => R && x > R.l - pad && x < R.r + pad && y > R.t - pad && y < R.b + pad;
  const spot = () => {
    for (let i = 0; i < 30; i++) {
      const q = { x: rnd(W * 0.08, W * 0.92), y: rnd(H * 0.1, H * 0.9) };
      if (!inR(q.x, q.y, 70)) return q;
    }
    return { x: W * 0.1, y: H * 0.85 };
  };
  let p = spot(), from = p, to = p, ang = rnd(0, 6.28), aim = ang;
  let mode = 'hover', timer = rnd(1.2, 2.4), zipT = 0, zipDur = 0.6, fireIn = 0.6, burst = 0, t = 0, last = 0, on = true;
  const bolts = [], sparks = [];
  new IntersectionObserver((es) => { on = es[0].isIntersecting; }).observe(box);
  const spark = (x, y, nx, ny) => {
    for (let i = 0; i < 9; i++) {
      const el = document.createElement('span');
      el.className = 'spark';
      box.appendChild(el);
      const a = Math.atan2(ny, nx) + rnd(-1.2, 1.2), v = rnd(120, 360);
      sparks.push({ el, x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: rnd(0.22, 0.42), age: 0 });
    }
  };
  const fire = () => {
    const el = document.createElement('span');
    el.className = 'bolt';
    box.appendChild(el);
    const x = p.x + Math.cos(ang) * NOSE, y = p.y + Math.sin(ang) * NOSE;
    bolts.push({ el, x, y, vx: Math.cos(ang) * SPEED, vy: Math.sin(ang) * SPEED, hits: 0, inside: inR(x, y, 0) });
  };
  const turn = (a, target, k) => { let d = target - a; d = Math.atan2(Math.sin(d), Math.cos(d)); return a + d * k; };
  const off = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
  // returns the wall normal the shot hit this frame, or null
  const hit = (b, px, py) => {
    if (b.x < 0) { b.x = 0; return [1, 0]; }
    if (b.x > W) { b.x = W; return [-1, 0]; }
    if (b.y < 0) { b.y = 0; return [0, 1]; }
    if (b.y > H) { b.y = H; return [0, -1]; }
    if (R) {
      const now = inR(b.x, b.y, 0);
      if (b.inside) { if (!now) b.inside = false; return null; }   // fired from over the screen: let it leave first
      if (now) {
        if (px <= R.l) { b.x = R.l; return [-1, 0]; }
        if (px >= R.r) { b.x = R.r; return [1, 0]; }
        if (py <= R.t) { b.y = R.t; return [0, -1]; }
        b.y = R.b; return [0, 1];
      }
    }
    return null;
  };
  const step = (now) => {
    requestAnimationFrame(step);
    const dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
    if (!on || !dt) return;
    t += dt;
    if (mode === 'hover') {
      timer -= dt;
      ang = turn(ang, aim, Math.min(1, dt * 7));
      fireIn -= dt;
      if (fireIn <= 0 && off(ang, aim) < 0.02) {   // only shoot once it is pointing where it aims
        ang = aim;
        if (burst <= 0) burst = 3 + Math.floor(Math.random() * 3);
        fire(); burst--;
        fireIn = burst > 0 ? 0.12 : rnd(0.8, 1.5);
        if (burst <= 0 && Math.random() < 0.6) aim = ang + rnd(-1.4, 1.4);
      }
      if (timer <= 0 && burst <= 0 && bolts.length === 0) {   // zip only once its shots are gone
        from = { x: p.x, y: p.y }; to = spot();
        if (Math.hypot(to.x - from.x, to.y - from.y) < W * 0.2) to = spot();
        mode = 'zip'; zipT = 0; zipDur = rnd(0.45, 0.7);
      }
    } else {
      zipT += dt;
      const k = Math.min(1, zipT / zipDur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      ang = turn(ang, Math.atan2(to.y - from.y, to.x - from.x), Math.min(1, dt * 14));
      p = { x: from.x + (to.x - from.x) * e, y: from.y + (to.y - from.y) * e };
      if (k >= 1) { mode = 'hover'; timer = rnd(1.6, 3.2); aim = rnd(0, 6.28); fireIn = 0.3; }
    }
    ship.style.transform = `translate(${p.x - ship.offsetWidth / 2}px, ${p.y - ship.offsetHeight / 2}px) rotate(${ang - BASE}rad)`;
    for (let i = bolts.length - 1; i >= 0; i--) {
      const b = bolts[i], px = b.x, py = b.y;
      b.x += b.vx * dt; b.y += b.vy * dt;
      const n = hit(b, px, py);
      if (n) {
        spark(b.x, b.y, n[0], n[1]);
        if (++b.hits > 1) { b.el.remove(); bolts.splice(i, 1); continue; }
        if (n[0]) b.vx = -b.vx; else b.vy = -b.vy;   // bounce once
      }
      b.el.style.transform = `translate(${b.x}px, ${b.y}px) rotate(${Math.atan2(b.vy, b.vx)}rad)`;
    }
    for (let i = sparks.length - 1; i >= 0; i--) {
      const s = sparks[i];
      s.age += dt;
      if (s.age >= s.life) { s.el.remove(); sparks.splice(i, 1); continue; }
      s.x += s.vx * dt; s.y += s.vy * dt; s.vx *= 0.9; s.vy *= 0.9;
      s.el.style.opacity = 1 - s.age / s.life;
      s.el.style.transform = `translate(${s.x}px, ${s.y}px) rotate(${Math.atan2(s.vy, s.vx)}rad)`;
    }
  };
  requestAnimationFrame(step);
})();
