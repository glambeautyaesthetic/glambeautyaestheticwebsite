/* Cookie consent for Google Ads.
   Google's tag only loads after a visitor taps Accept. The choice is kept for 6 months,
   and "Cookie settings" in the footer lets them change it at any time.
   Conversions (WhatsApp and Book Now taps) are sent by small listeners in each page, only once gtag exists.
   Ad personalisation stays off: this is a clinic, and page addresses can hint at someone's health. */
(function () {
  "use strict";
  var ADS_ID = "AW-18601411073";
  var KEY = "gba-cookie-choice";
  var MAX_AGE = 182 * 24 * 60 * 60 * 1000;
  var DENIED = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied" };
  var loaded = false, banner = null, opener = null, sessionChoice = null;

  function readChoice() {
    try {
      var saved = JSON.parse(localStorage.getItem(KEY));
      var age = saved ? Date.now() - saved.time : -1;
      if (saved && (saved.choice === "accepted" || saved.choice === "rejected") && age >= 0 && age < MAX_AGE) return saved.choice;
    } catch (e) { /* storage is blocked or damaged: ask again */ }
    return sessionChoice;
  }
  function saveChoice(choice) {
    try {
      localStorage.setItem(KEY, JSON.stringify({ choice: choice, time: Date.now() }));
      sessionChoice = null;
    } catch (e) { sessionChoice = choice; }
  }

  /* ---------- Google tag ---------- */
  function loadTag() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", DENIED);
    window.gtag("consent", "update", { ad_storage: "granted", ad_user_data: "granted" });
    window.gtag("set", "ads_data_redaction", true);
    window.gtag("js", new Date());
    window.gtag("config", ADS_ID, { allow_ad_personalization_signals: false });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ADS_ID;
    document.head.appendChild(s);
  }
  function clearAdData() {
    var parts = location.hostname.split(".");
    document.cookie.split(";").forEach(function (c) {
      var name = c.split("=")[0].trim();
      if (!/^(_gcl_|_gac_)/.test(name)) return;
      var gone = name + "=; Max-Age=0; path=/";
      document.cookie = gone;
      for (var i = 0; i < parts.length - 1; i++) document.cookie = gone + "; domain=." + parts.slice(i).join(".");
    });
    try {
      Object.keys(localStorage).forEach(function (k) { if (k.indexOf("_gcl") === 0) localStorage.removeItem(k); });
    } catch (e) { /* storage is blocked, so there's nothing to clear */ }
  }
  function stopTag() {
    if (loaded && typeof window.gtag === "function") window.gtag("consent", "update", DENIED);
    window.gtag = undefined; // WhatsApp links open as usual, with no conversion sent
    clearAdData();
  }

  /* ---------- Banner ---------- */
  function build() {
    banner = document.createElement("section");
    banner.className = "consent";
    banner.hidden = true;
    banner.tabIndex = -1;
    banner.setAttribute("aria-labelledby", "consent-title");
    banner.innerHTML =
      '<h2 id="consent-title">Advertising cookies</h2>' +
      '<p>Can we use Google Ads cookies to see which adverts lead to WhatsApp messages and bookings? Google would receive details such as the page you\'re on, which may suggest a treatment you\'re interested in. ' +
      'The site works the same either way. <a href="/privacy-policy/#other-companies">Privacy policy</a></p>' +
      '<p class="consent-now" hidden></p>' +
      '<div class="consent-btns">' +
      '<button type="button" class="btn" data-choice="rejected">Reject</button>' +
      '<button type="button" class="btn" data-choice="accepted">Accept</button></div>';
    document.body.appendChild(banner);
    banner.addEventListener("click", function (e) {
      var b = e.target.closest("[data-choice]");
      if (b) choose(b.getAttribute("data-choice"));
    });
    banner.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && readChoice()) hide();
    });
  }
  function show() {
    var now = banner.querySelector(".consent-now"), choice = readChoice();
    now.hidden = !choice;
    now.textContent = choice ? "Your current choice: " + choice + "." : "";
    banner.hidden = false;
    document.documentElement.classList.add("consent-open");
  }
  function hide() {
    banner.hidden = true;
    document.documentElement.classList.remove("consent-open");
    if (opener) { opener.focus({ preventScroll: true }); opener = null; }
  }
  function choose(choice) {
    saveChoice(choice);
    if (choice === "accepted") {
      loadTag();
      hide();
    } else {
      var wasLoaded = loaded;
      stopTag();
      hide();
      if (wasLoaded && !sessionChoice) location.reload(); // removes Google's script from this page
    }
  }

  /* ---------- Start ---------- */
  if (readChoice() === "accepted") loadTag();
  else clearAdData(); // also removes cookies set before this banner was added

  build();
  if (!readChoice()) show();

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-cookie-settings]");
    if (!b) return;
    opener = b;
    show();
    banner.focus({ preventScroll: true });
  });

  // A choice made in another tab applies here too
  window.addEventListener("storage", function (e) {
    if (e.key !== KEY && e.key !== null) return;
    var choice = readChoice();
    if (choice === "accepted") {
      if (loaded && typeof window.gtag !== "function") return; // switched off earlier; starts again on the following page
      loadTag();
    } else {
      stopTag();
    }
    if (choice) { opener = null; hide(); } else show();
  });
})();
