/* Lightweight click-to-zoom lightbox for .ctp-chart figures (navigation.instant safe) */
(function () {
  var overlay = null;
  var overlayImg = null;
  var overlayCaption = null;

  function ensureOverlay() {
    if (overlay) return;
    overlay = document.createElement("div");
    overlay.className = "ctp-lightbox";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Expanded chart view");
    overlay.innerHTML =
      '<div class="ctp-lightbox__backdrop"></div>' +
      '<div class="ctp-lightbox__panel">' +
      '  <button type="button" class="ctp-lightbox__close" aria-label="Close expanded chart">&times;</button>' +
      '  <img class="ctp-lightbox__img" alt="" />' +
      '  <p class="ctp-lightbox__caption"></p>' +
      "</div>";
    document.body.appendChild(overlay);
    overlayImg = overlay.querySelector(".ctp-lightbox__img");
    overlayCaption = overlay.querySelector(".ctp-lightbox__caption");

    overlay.querySelector(".ctp-lightbox__backdrop").addEventListener("click", closeLightbox);
    overlay.querySelector(".ctp-lightbox__close").addEventListener("click", closeLightbox);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && overlay.classList.contains("is-open")) {
        closeLightbox();
      }
    });
  }

  function closeLightbox() {
    if (!overlay) return;
    overlay.classList.remove("is-open");
    document.body.style.overflow = "";
  }

  function openLightbox(img) {
    ensureOverlay();
    overlayImg.src = img.currentSrc || img.src;
    overlayImg.alt = img.alt || "";
    var fig = img.closest(".ctp-chart");
    var cap = fig ? fig.querySelector("figcaption") : null;
    overlayCaption.textContent = cap ? cap.textContent : img.alt || "";
    overlay.classList.add("is-open");
    document.body.style.overflow = "hidden";
  }

  function bindCharts() {
    document.querySelectorAll(".ctp-chart img").forEach(function (img) {
      if (img.dataset.ctpLightboxBound === "1") return;
      img.dataset.ctpLightboxBound = "1";
      img.addEventListener("click", function () {
        openLightbox(img);
      });
    });
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(bindCharts);
  } else {
    document.addEventListener("DOMContentLoaded", bindCharts);
  }
})();
