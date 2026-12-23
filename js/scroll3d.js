/* ========================================
   SCROLL3D.JS - Scroll progress for the 3D scenes.
   Each [data-scroll3d] element gets a custom property --p from 0 to 1 as its
   centre travels between two heights in the window (data-from, data-to, as a
   fraction of window height). All the motion itself is CSS (transform and
   opacity only) in css/style.css. The CSS default is --p: 1, the finished
   state, so no JavaScript or prefers-reduced-motion shows a still picture.
   ======================================== */

(function () {
  "use strict";

  var scenes = Array.prototype.map.call(document.querySelectorAll("[data-scroll3d]"), function (el) {
    return { el: el, from: +el.getAttribute("data-from") || 0.9, to: +el.getAttribute("data-to") || 0.4, now: null, start: 0, end: 1 };
  });
  if (!scenes.length || !window.requestAnimationFrame) return;

  var MIN_TRAVEL = 220; // px of scroll a scene gets even when it starts on screen
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var rafId = null;

  function measure() {
    var vh = window.innerHeight;
    var y = window.pageYOffset;
    var maxScroll = Math.max(0, document.documentElement.scrollHeight - vh);
    scenes.forEach(function (s) {
      var rect = s.el.getBoundingClientRect();
      var centre = rect.top + y + rect.height / 2;
      s.start = Math.max(0, centre - s.from * vh);
      s.end = Math.max(s.start + MIN_TRAVEL, centre - s.to * vh);
      // Short page: finish by the time the visitor reaches the bottom
      if (s.end > maxScroll) {
        s.end = maxScroll;
        s.start = Math.max(0, Math.min(s.start, s.end - MIN_TRAVEL));
      }
      s.still = s.end - s.start < 40; // no room to scroll: show the finished state
    });
  }

  function tick() {
    rafId = null;
    var y = window.pageYOffset;
    var moving = false;
    scenes.forEach(function (s) {
      var goal = s.still ? 1 : Math.min(1, Math.max(0, (y - s.start) / (s.end - s.start)));
      if (s.now === goal) return;
      if (s.now === null || Math.abs(goal - s.now) < 0.002) s.now = goal;
      else { s.now += (goal - s.now) * 0.16; moving = true; }
      s.el.style.setProperty("--p", s.now.toFixed(4));
    });
    if (moving) request();
  }

  function request() {
    if (rafId === null && !reduce.matches) rafId = window.requestAnimationFrame(tick);
  }

  function refresh() { measure(); request(); }

  function applyMotionPreference() {
    if (reduce.matches) {
      if (rafId !== null) { window.cancelAnimationFrame(rafId); rafId = null; }
      scenes.forEach(function (s) { s.now = null; s.el.style.removeProperty("--p"); });
    } else {
      refresh();
    }
  }

  window.addEventListener("scroll", request, { passive: true });
  window.addEventListener("resize", refresh);
  window.addEventListener("load", refresh);
  // Cards on the home page load after the first paint and move everything below them
  if (window.ResizeObserver) new ResizeObserver(refresh).observe(document.body);
  if (reduce.addEventListener) reduce.addEventListener("change", applyMotionPreference);

  applyMotionPreference();
})();
