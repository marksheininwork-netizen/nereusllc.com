/* Replaces the Base44/React runtime for nereusllc.com:
   - entrance animations (same timings as the original framer-motion settings)
   - mobile menu (same markup and classes as the original)
   - footer year, 404 page text and "Go Home" button */
(function () {
  var ease = "cubic-bezier(0.25, 0.1, 0.25, 1)";
  function show(el) {
    var d = parseFloat(el.getAttribute("data-dur")) || 0.6, dl = parseFloat(el.getAttribute("data-delay")) || 0;
    el.style.transition = "opacity " + d + "s " + ease + " " + dl + "s, transform " + d + "s " + ease + " " + dl + "s";
    requestAnimationFrame(function () { requestAnimationFrame(function () {
      el.style.opacity = "1"; el.style.transform = "none";
    }); });
  }
  var els = document.querySelectorAll("[data-anim]");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var io = (!reduce && "IntersectionObserver" in window) ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); show(e.target); } });
  }) : null;
  els.forEach(function (el) {
    if (reduce) { el.style.opacity = "1"; el.style.transform = "none"; return; }
    if (el.getAttribute("data-anim") === "load" || !io) show(el); else io.observe(el);
  });

  var y = document.querySelector("[data-year]");
  if (y) y.textContent = String(new Date().getFullYear());

  var btn = document.querySelector("[data-menu-toggle]");
  if (btn) {
    var nav = btn.closest("nav"), open = false, panel = null;
    var menuIcon = btn.innerHTML;
    var xIcon = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-x w-6 h-6"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg>';
    function set(v) {
      open = v; btn.innerHTML = v ? xIcon : menuIcon;
      if (v) {
        panel = document.createElement("div");
        panel.className = "md:hidden bg-primary border-t border-white/10 px-6 py-6 space-y-4";
        [["About", "#about"], ["Products", "#products"], ["Contact", "#contact"]].forEach(function (l) {
          var a = document.createElement("a");
          a.href = l[1]; a.textContent = l[0];
          a.className = "block text-white/70 hover:text-white font-body text-sm tracking-wider uppercase";
          a.addEventListener("click", function () { set(false); });
          panel.appendChild(a);
        });
        var g = document.createElement("a");
        g.href = "mailto:info@nereusllc.com"; g.textContent = "Get in Touch";
        g.className = "block text-center px-5 py-2.5 bg-secondary text-white font-body text-sm tracking-wider rounded-sm";
        panel.appendChild(g);
        nav.appendChild(panel);
      } else if (panel) { panel.remove(); panel = null; }
    }
    btn.addEventListener("click", function () { set(!open); });
  }

  var miss = document.querySelector("[data-missing-page]");
  if (miss) {
    var name = location.pathname.substring(1);
    miss.textContent = '"' + name + '"';
    var seg = name.split("/")[0];
    if (seg) document.title = seg.charAt(0).toUpperCase() + seg.slice(1) + " | Nereus LLC";
  }
  var home = document.querySelector("[data-go-home]");
  if (home) home.addEventListener("click", function () { location.href = "/"; });
})();
