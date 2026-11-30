(function () {
  "use strict";

  // Links to "downloads.html#packages" skip the donation form.
  function updateSupportVisibility() {
    var support = document.getElementById("support");
    if (support) {
      support.hidden = window.location.hash === "#packages";
    }
  }

  // Content blockers can block the Donorbox form. Show a link to the
  // Donorbox page unless the form reports that it has loaded.
  function watchDonationForm() {
    var fallback = document.getElementById("donation-fallback");
    if (!fallback) {
      return;
    }
    var loaded = false;
    fallback.hidden = true;
    window.addEventListener("message", function (event) {
      if (event.origin === "https://donorbox.org" && event.data && event.data.from === "dbox") {
        loaded = true;
        fallback.hidden = true;
      }
    });
    window.setTimeout(function () {
      if (!loaded) {
        fallback.hidden = false;
      }
    }, 5000);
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
  watchDonationForm();

  var platform = detectPlatform();
  var card = platform && document.querySelector('.platform[data-os="' + platform + '"]');
  if (card) {
    card.classList.add("is-detected");
  }
})();
