(function () {
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: .12 }) : null;
  document.querySelectorAll(".rv").forEach(function (el) { io ? io.observe(el) : el.classList.add("in"); });
  var r = document.getElementById("scene"); if (!r) return;
  var S = BX.s, Q = BX.q, say = r.querySelector(".say"), st = r.querySelector(".say-t"), ai = r.querySelector(".aiq"),
      at = r.querySelector(".ai-t"), dv = r.querySelectorAll(".dev"), i = 0;
  function show(k) {
    var s = S[k]; st.textContent = Q[0] + s.say + Q[1]; at.textContent = s.ai;
    dv.forEach(function (d, j) { d.querySelector(".v").textContent = s.v[j]; d.classList.toggle("on", !!s.on[j]); });
  }
  show(0);
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  setInterval(function () {
    if (document.hidden) return;
    say.classList.add("out"); ai.classList.add("out");
    setTimeout(function () { i = (i + 1) % S.length; show(i); say.classList.remove("out"); ai.classList.remove("out"); }, 420);
  }, 4200);
})();
