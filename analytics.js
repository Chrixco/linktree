// Google Analytics (property "Linktree", G-SQT5TVCPGH).
// Nothing is loaded until the visitor accepts cookies in the banner (GDPR); the choice is remembered.
(function () {
  var ID = "G-SQT5TVCPGH";
  var KEY = "analytics-consent";

  function loadAnalytics() {
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", ID);
  }

  function remember(choice) {
    try { localStorage.setItem(KEY, choice); } catch (e) {}
  }

  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  if (choice === "granted") { loadAnalytics(); return; }
  if (choice === "denied") { return; }

  document.addEventListener("DOMContentLoaded", function () {
    var banner = document.createElement("div");
    banner.className = "position-fixed bottom-0 start-0 end-0 bg-dark text-light p-3 d-flex flex-wrap align-items-center justify-content-center gap-2";
    banner.style.zIndex = "1000";
    banner.innerHTML =
      '<span class="me-2 small">This site uses Google Analytics cookies to count visits. Is that OK?</span>' +
      '<button type="button" class="btn btn-sm btn-light" data-choice="granted">Accept</button>' +
      '<button type="button" class="btn btn-sm btn-outline-light" data-choice="denied">Decline</button>';
    banner.addEventListener("click", function (e) {
      var picked = e.target.getAttribute("data-choice");
      if (!picked) return;
      remember(picked);
      if (picked === "granted") loadAnalytics();
      banner.remove();
    });
    document.body.appendChild(banner);
  });
})();
