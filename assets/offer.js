/* December offer pop-up.
   Shows on every page load (as the client asked), never on the privacy policy,
   and not at all after the offer ends. Nothing is stored on the visitor's device. */
(function () {
  "use strict";
  var ENDS = Date.UTC(2027, 0, 1); // midnight at the end of 31 December 2026, London time
  var CODE = "20Glam";
  var BOOK = "https://facesconsent.com/clinics/glam-beauty-aesthetics-382436/madina?clinicName=madina&utm_source=website&utm_medium=offer_popup&utm_content=december-offer";
  var WHATSAPP = "https://wa.me/447988347194?text=" + encodeURIComponent("Hi, I'd like to use the code " + CODE + " for a December appointment.");

  if (Date.now() >= ENDS) return;
  if (/^\/privacy-policy\//.test(location.pathname)) return;
  if (typeof HTMLDialogElement !== "function") return;

  var d = document.createElement("dialog");
  d.className = "offer";
  d.setAttribute("aria-labelledby", "offer-title");
  d.innerHTML =
    '<button type="button" class="offer-x" aria-label="Close offer">&times;</button>' +
    '<span class="offer-eyebrow">December offer</span>' +
    '<h2 id="offer-title">Only 4 spots are available for December</h2>' +
    '<p class="offer-lead">Book quickly and get <strong>20% off</strong>. Type this code on WhatsApp before booking:</p>' +
    '<div class="offer-code"><span>' + CODE + '</span><button type="button" class="offer-copy">Copy code</button></div>' +
    '<div class="offer-opening">' +
    '<span class="offer-opening-title">Opening prices, first 3 customers only</span>' +
    '<ul>' +
    '<li><span>Multi-vitamin microneedling</span><b>£35</b></li>' +
    '<li><span>Korean glass facial 9-in-1</span><b>£35</b></li>' +
    '</ul></div>' +
    '<div class="offer-ctas">' +
    '<a class="btn btn-light" data-cta="offer-whatsapp" href="' + WHATSAPP + '" target="_blank" rel="noopener">Claim on WhatsApp</a>' +
    '<a class="btn btn-outline-light" data-cta="offer-book" href="' + BOOK + '">Book now</a>' +
    '</div>' +
    '<p class="offer-terms">Ends 31 December 2026. Not available on prescription-only treatments. While spots last.</p>';

  function close() {
    if (d.open) d.close();
  }
  d.querySelector(".offer-x").addEventListener("click", close);
  // a click on the dimmed area around the flyer closes it
  d.addEventListener("click", function (e) { if (e.target === d) close(); });

  var copy = d.querySelector(".offer-copy");
  copy.addEventListener("click", function () {
    var done = function () { copy.textContent = "Copied"; setTimeout(function () { copy.textContent = "Copy code"; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(CODE).then(done, function () {});
  });

  document.body.appendChild(d);
  // a short pause, so visitors see the page first
  setTimeout(function () {
    if (!d.open && !document.querySelector("dialog[open]")) d.showModal();
  }, 2500);
})();
