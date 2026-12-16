/* EDIT HERE: add verified numbers only. They appear across every page. */
var AGENCY = {
  hideExpiredUpdates: false, // set true when going live: dated items disappear after their end date
  phone: "+8801815859705",     // e.g. "+8801XXXXXXXXX"
  whatsapp: "8801612917054"   // digits only with country code, e.g. "8801XXXXXXXXX"
};

(function () {
  var $ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var btn = document.querySelector(".menu-btn"), nav = document.querySelector(".nav");
  function menu(open) {
    nav.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", open);
    document.body.style.overflow = open ? "hidden" : "";
  }
  btn.addEventListener("click", function () { menu(!nav.classList.contains("open")); });
  $("a", nav).forEach(function (a) { a.addEventListener("click", function () { menu(false); }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") menu(false); });

  /* Online photos: try the backup file, else leave the labelled box. */
  $("img.web").forEach(function (img) {
    function next() {
      var list = (img.getAttribute("data-next") || "").split("|").filter(Boolean);
      if (!list.length) return img.remove();
      img.setAttribute("data-next", list.slice(1).join("|")); img.src = list[0];
    }
    img.addEventListener("error", next);
    if (img.complete && !img.naturalWidth && img.currentSrc) next();
  });

  /* Updates carousel */
  $("[data-carousel]").forEach(function (car) {
    var track = car.querySelector(".track"), dots = $(".dots button", car), timer = null, paused = false;
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (AGENCY.hideExpiredUpdates || AGENCY.hideExpiredOffers) $(".slide[data-expires]", track).forEach(function (s) {
      if (new Date(s.getAttribute("data-expires") + "T23:59:59") < new Date()) s.remove();
    });
    var slides = $(".slide", track);
    if (!slides.length) { car.closest("section").hidden = true; return; }
    dots.forEach(function (d, i) { if (i >= slides.length) d.remove(); });
    dots = $(".dots button", car);
    function idx() { return Math.round(track.scrollLeft / track.clientWidth); }
    function go(i) { track.scrollTo({ left: ((i + slides.length) % slides.length) * track.clientWidth, behavior: reduce ? "auto" : "smooth" }); }
    function mark() { var k = idx(); dots.forEach(function (d, i) { d.setAttribute("aria-current", i === k); }); }
    track.addEventListener("scroll", mark); mark();
    car.querySelector(".prev").addEventListener("click", function () { go(idx() - 1); });
    car.querySelector(".next").addEventListener("click", function () { go(idx() + 1); });
    dots.forEach(function (d, i) { d.addEventListener("click", function () { go(i); }); });
    if (slides.length < 2) { $(".car-btn,.dots", car).forEach(function (e) { e.hidden = true; }); return; }
    function start() { if (reduce || timer) return; timer = setInterval(function () { if (!paused && !document.hidden) go(idx() + 1); }, 6000); }
    ["mouseenter", "focusin", "touchstart"].forEach(function (e) { car.addEventListener(e, function () { paused = true; }, { passive: true }); });
    ["mouseleave", "focusout"].forEach(function (e) { car.addEventListener(e, function () { paused = false; }); });
    car.addEventListener("touchend", function () { setTimeout(function () { paused = false; }, 8000); }, { passive: true });
    start();
  });

  /* Fill the inquiry message when a visitor comes from an update or offer */
  var item = (location.search.match(/[?&](?:update|offer)=([^&]+)/) || [])[1];
  if (item) { var d = document.querySelector('#contact-form textarea[name="Details"]');
    if (d) d.value = "I would like details about: " + decodeURIComponent(item.replace(/\+/g, " ")); }

  if (AGENCY.whatsapp) $("[data-wa]").forEach(function (a) {
    a.href = "https://wa.me/" + AGENCY.whatsapp; a.target = "_blank"; a.rel = "noopener";
    var t = a.querySelector("[data-wa-label]"); if (t) t.textContent = "WhatsApp";
  });
  if (AGENCY.phone) {
    $("[data-phone]").forEach(function (el) {
      el.innerHTML = ""; var a = document.createElement("a");
      a.href = "tel:" + AGENCY.phone; a.textContent = AGENCY.phone; el.appendChild(a);
    });
    $("[data-call]").forEach(function (a) { a.href = "tel:" + AGENCY.phone; var t = a.querySelector("[data-call-label]"); if (t) t.textContent = "Call"; });
  }

  /* Preview forms do not send. They prepare the message so the visitor can send it. */
  $("form[data-inquiry]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var lines = [f.getAttribute("data-inquiry")];
      $("input,select,textarea", f).forEach(function (el) {
        if (el.name && el.value) lines.push(el.name + ": " + el.value);
      });
      var msg = lines.join("\n"), box = f.querySelector(".result");
      box.hidden = false;
      box.querySelector("textarea").value = msg;
      box.querySelector("[data-mail]").href = "mailto:al-manasiktours@gmail.com?subject=" +
        encodeURIComponent(lines[0]) + "&body=" + encodeURIComponent(msg);
      var w = box.querySelector("[data-send-wa]");
      if (AGENCY.whatsapp) { w.hidden = false; w.href = "https://wa.me/" + AGENCY.whatsapp + "?text=" + encodeURIComponent(msg); }
      box.scrollIntoView({ block: "nearest" });
    });
    var copy = f.querySelector("[data-copy]");
    copy.addEventListener("click", function () {
      var t = f.querySelector(".result textarea");
      function fallback() { t.select(); copy.textContent = "Selected. Press copy"; }
      if (!navigator.clipboard) return fallback();
      navigator.clipboard.writeText(t.value).then(function () { copy.textContent = "Copied"; }, fallback);
    });
  });
})();
