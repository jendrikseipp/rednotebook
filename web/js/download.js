(function () {
  "use strict";

  // Links to "downloads.html#packages" skip the donation form.
  function updateSupportVisibility() {
    var support = document.getElementById("support");
    if (support) {
      support.hidden = window.location.hash === "#packages";
    }
  }

  function detectPlatform() {
    var platform = (navigator.userAgentData && navigator.userAgentData.platform) ||
      navigator.platform || "";
    var agent = platform + " " + navigator.userAgent;
    if (/Android|iPhone|iPad|iPod/i.test(agent)) {
      return null;
    }
    if (/Win/i.test(agent)) {
      return "windows";
    }
    if (/Mac/i.test(agent)) {
      return "macos";
    }
    if (/Linux|X11|BSD/i.test(agent)) {
      return "linux";
    }
    return null;
  }

  updateSupportVisibility();
  window.addEventListener("hashchange", updateSupportVisibility);

  var platform = detectPlatform();
  var card = platform && document.querySelector('.platform[data-os="' + platform + '"]');
  if (card) {
    card.classList.add("is-detected");
  }
})();
