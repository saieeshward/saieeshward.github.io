/* ========================================
   MAIN.JS - Portfolio Scripts (Multi-Page)
   ======================================== */

(function ($) {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion) $.fx.off = true; // jQuery fades become instant

  // --- Typed.js (Home page only) ---
  // The markup already says "agents you can check". Type through the list once, then rest there.
  if (document.getElementById("typed") && !reduceMotion) {
    new Typed("#typed", {
      strings: [
        "agents you can check",
        "comic readers",
        "page unshufflers",
        "whale song classifiers",
        "a decent eggs benedict",
        "agents you can check"
      ],
      showCursor: false, // .status-cursor in the markup is the cursor
      startDelay: 3000, // hold the words that are already in the markup, then start typing
      typeSpeed: 55,
      backSpeed: 30,
      backDelay: 2000,
      smartBackspace: true,
      onComplete: function () { $(".status-cursor").addClass("is-done"); }
    });
  }

  // --- Navbar shrink on scroll ---
  $(window).on("scroll", function () {
    if ($(this).scrollTop() > 50) {
      $("#topNav").addClass("scrolled");
    } else {
      $("#topNav").removeClass("scrolled");
    }
  });

  // --- Collapse mobile nav on link click ---
  $(".navbar-nav .nav-link").on("click", function () {
    $(".navbar-collapse").collapse("hide");
  });

  // --- Scroll reveal ---
  function revealElements() {
    $(".fade-up").each(function () {
      var elementTop = $(this).offset().top;
      var viewportBottom = $(window).scrollTop() + $(window).height();
      if (elementTop < viewportBottom - 60) {
        $(this).addClass("visible");
      }
    });
  }

  $(window).on("scroll", revealElements);
  // Trigger on load with slight delay for page paint
  setTimeout(revealElements, 100);

  // --- Project filter (Projects page) ---
  $(".filter-btn").on("click", function () {
    var filter = $(this).data("filter");

    $(".filter-btn").removeClass("active").attr("aria-pressed", "false");
    $(this).addClass("active").attr("aria-pressed", "true");

    $(".earlier-work").prop("open", filter !== "all");

    if (filter === "all") {
      $(".project-item").fadeIn(300);
    } else {
      $(".project-item").each(function () {
        if ($(this).data("category") === filter) {
          $(this).fadeIn(300);
        } else {
          $(this).fadeOut(200);
        }
      });
    }
  });

  // --- Dialogs ---
  // While one is open the rest of the page is inert, so Tab and screen readers stay inside it.
  // Returns the function that undoes it. They can stack: a PDF opens on top of a details view.
  function holdPage(dialog) {
    var overflow = document.body.style.overflow;
    var rest = Array.prototype.filter.call(document.body.children, function (el) { return el !== dialog && !el.inert; });
    rest.forEach(function (el) { el.inert = true; });
    document.body.style.overflow = "hidden";
    return function () {
      rest.forEach(function (el) { el.inert = false; });
      document.body.style.overflow = overflow;
    };
  }

  // --- In-site PDF viewer ---
  // On-site PDFs (assets/...pdf) open in an overlay instead of leaving the site.
  // Phones and browsers without a built-in PDF viewer keep the normal link.
  (function () {
    var canPreview = function () {
      if (window.matchMedia("(max-width: 767px)").matches) return false;
      if (typeof navigator.pdfViewerEnabled === "boolean") return navigator.pdfViewerEnabled;
      return true;
    };

    var modal, frame, titleEl, openBtn, dlBtn, lastFocus, release;

    function build() {
      modal = document.createElement("div");
      modal.className = "pdf-modal";
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-modal", "true");
      modal.setAttribute("aria-labelledby", "pdfModalTitle");
      modal.innerHTML =
        '<div class="pdf-modal-backdrop" data-close></div>' +
        '<div class="pdf-modal-panel">' +
          '<div class="pdf-modal-bar">' +
            '<span class="pdf-modal-title" id="pdfModalTitle"></span>' +
            '<div class="pdf-modal-actions">' +
              '<a class="pdf-modal-btn" data-open target="_blank" rel="noopener noreferrer"><i class="fas fa-up-right-from-square"></i> Open in new tab</a>' +
              '<a class="pdf-modal-btn" data-download download><i class="fas fa-download"></i> Download</a>' +
              '<button type="button" class="pdf-modal-close" data-close aria-label="Close"><i class="fas fa-xmark"></i></button>' +
            '</div>' +
          '</div>' +
          '<iframe class="pdf-modal-frame" title="Document preview"></iframe>' +
        '</div>';
      document.body.appendChild(modal);
      frame = modal.querySelector("iframe");
      titleEl = modal.querySelector(".pdf-modal-title");
      openBtn = modal.querySelector("[data-open]");
      dlBtn = modal.querySelector("[data-download]");
      modal.addEventListener("click", function (e) {
        if (e.target.closest("[data-close]")) close();
      });
    }

    function open(href, title, isPdf) {
      if (!modal) build();
      lastFocus = document.activeElement;
      titleEl.textContent = title;
      openBtn.href = href;
      dlBtn.href = href;
      dlBtn.style.display = isPdf === false ? "none" : "";
      frame.src = href;
      modal.classList.add("open");
      release = holdPage(modal);
      modal.querySelector(".pdf-modal-close").focus();
    }

    function close() {
      modal.classList.remove("open");
      frame.src = "about:blank";
      release();
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && modal && modal.classList.contains("open")) { e.preventDefault(); e.stopImmediatePropagation(); close(); }
    });

    document.addEventListener("click", function (e) {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      var a = e.target.closest("a[href]");
      if (!a || a.closest(".pdf-modal")) return;
      var href = a.getAttribute("href");
      var isPdf = /^(?!https?:|\/\/)[^?#]*\.pdf(?:[?#].*)?$/i.test(href);
      var isReport = /^assets\/reports\/[^?#]*\.html?$/i.test(href);
      if (!isPdf && !isReport) return;
      if (isReport && window.matchMedia("(max-width: 767px)").matches) return;
      if (isPdf && !canPreview()) return;
      e.preventDefault();
      var card = a.closest(".project-card, .pub-card, .patent-card, .work-card");
      var heading = card && card.querySelector("h2, h3, h4");
      var title = heading ? heading.textContent.trim() : (a.textContent.trim() || "Document");
      open(href, title, isPdf);
    });
  })();

  // --- Photo lightbox (Research page, the ring of plates) ---
  // Click or press Enter on a dish photo to view it large; arrows/swipe to move, Esc to close.
  (function () {
    var strip = document.querySelector(".gallery-strip");
    if (!strip) return;

    var lastFocused = null;
    var release = null;
    var currentIndex = 0;
    var items = Array.prototype.map.call(strip.querySelectorAll("img"), function (img, i) {
      var alt = img.getAttribute("alt");
      img.setAttribute("tabindex", "0");
      img.setAttribute("role", "button");
      img.setAttribute("aria-label", "View photo: " + alt);
      img.addEventListener("click", function () { lastFocused = img; open(i); });
      img.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); lastFocused = img; open(i); }
      });
      // Keyboard focus turns the ring so this photo faces the visitor (12 photos, 30 degrees each)
      img.addEventListener("focus", function () {
        if (img.matches(":focus-visible")) strip.style.setProperty("--angle", (-30 * i) + "deg");
      });
      return { src: img.getAttribute("data-full"), alt: alt };
    });
    strip.addEventListener("focusout", function () { strip.style.removeProperty("--angle"); });
    // Safari loads a lazy photo only when it swings into view, which leaves gaps on the board.
    // Load all twelve together as the board comes near.
    new IntersectionObserver(function (entries, observer) {
      if (!entries[0].isIntersecting) return;
      observer.disconnect();
      strip.querySelectorAll("img").forEach(function (img) { img.loading = "eager"; });
    }, { rootMargin: "900px" }).observe(strip);

    var lightbox = document.createElement("div");
    lightbox.className = "lightbox";
    lightbox.setAttribute("role", "dialog");
    lightbox.setAttribute("aria-modal", "true");
    lightbox.setAttribute("aria-label", "Photo viewer");
    lightbox.innerHTML =
      '<div class="lightbox-backdrop"></div>' +
      '<button type="button" class="lightbox-close" aria-label="Close"><i class="fas fa-xmark"></i></button>' +
      '<button type="button" class="lightbox-prev" aria-label="Previous photo"><i class="fas fa-chevron-left"></i></button>' +
      '<button type="button" class="lightbox-next" aria-label="Next photo"><i class="fas fa-chevron-right"></i></button>' +
      '<img class="lightbox-img" src="" alt="" />' +
      '<div class="lightbox-caption"></div>';
    document.body.appendChild(lightbox);

    var lightboxImg = lightbox.querySelector(".lightbox-img");
    var caption = lightbox.querySelector(".lightbox-caption");
    var closeBtn = lightbox.querySelector(".lightbox-close");

    function render(index) {
      currentIndex = (index + items.length) % items.length;
      var item = items[currentIndex];
      lightboxImg.src = item.src;
      lightboxImg.alt = item.alt;
      caption.textContent = (item.alt ? item.alt + " · " : "") + (currentIndex + 1) + " / " + items.length;
    }

    function open(index) {
      render(index);
      lightbox.classList.add("open");
      release = holdPage(lightbox);
      closeBtn.focus();
    }

    function close() {
      lightbox.classList.remove("open");
      release();
      if (lastFocused && lastFocused.focus) lastFocused.focus();
    }

    lightbox.querySelector(".lightbox-backdrop").addEventListener("click", close);
    closeBtn.addEventListener("click", close);
    lightbox.querySelector(".lightbox-prev").addEventListener("click", function () { render(currentIndex - 1); });
    lightbox.querySelector(".lightbox-next").addEventListener("click", function () { render(currentIndex + 1); });

    document.addEventListener("keydown", function (e) {
      if (!lightbox.classList.contains("open")) return;
      if (e.key === "Escape") { e.preventDefault(); close(); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); render(currentIndex - 1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); render(currentIndex + 1); }
    });

    var touchStartX = 0, touchStartY = 0;
    lightbox.addEventListener("touchstart", function (e) {
      touchStartX = e.changedTouches[0].clientX;
      touchStartY = e.changedTouches[0].clientY;
    }, { passive: true });
    lightbox.addEventListener("touchend", function (e) {
      var dx = e.changedTouches[0].clientX - touchStartX;
      var dy = e.changedTouches[0].clientY - touchStartY;
      if (Math.abs(dx) >= 40 && Math.abs(dx) > Math.abs(dy)) render(dx > 0 ? currentIndex - 1 : currentIndex + 1);
    });
  })();

  // --- Project filter counts ---
  $(".filter-btn").each(function () {
    var f = $(this).data("filter");
    var n = f === "all" ? $(".project-item").length
      : $(".project-item").filter(function () { return $(this).data("category") === f; }).length;
    if (n) $(this).append('<span class="filter-count">' + n + '</span>');
  });

  // --- Copy to clipboard (email, BibTeX) ---
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy") ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }
  function flash(btn, label) {
    var original = btn.getAttribute("data-label") || btn.innerHTML;
    btn.setAttribute("data-label", original);
    btn.innerHTML = label;
    btn.classList.add("is-copied");
    clearTimeout(btn._t);
    btn._t = setTimeout(function () { btn.innerHTML = original; btn.classList.remove("is-copied"); }, 1800);
  }

  var BIBTEX = {
    csitss2023:
      "@inproceedings{saieeshwar2023cetacean,\n" +
      "  title     = {An Analytical Approach for Cetacean Family Species Detection Using Auditory Hybrid Algorithms for Multi-Class Classification},\n" +
      "  author    = {D, Sai Eeshwar and Pande, Sagar Dhanraj},\n" +
      "  booktitle = {IEEE CSITSS 2023},\n" +
      "  year      = {2023},\n" +
      "  doi       = {10.1109/CSITSS60515.2023.10333321}\n" +
      "}",
    icctdc2025:
      "@inproceedings{saieeshwar2025hybrid,\n" +
      "  title     = {Hybrid Time Series Forecasting with ARIMA, Echo State Networks, and LSTM},\n" +
      "  author    = {D, Sai Eeshwar and Talupuri, Pranavesh Kumar and Shivkumar, Aarush and Naseeba, Beebi},\n" +
      "  booktitle = {IEEE ICCTDC 2025},\n" +
      "  year      = {2025},\n" +
      "  doi       = {10.1109/ICCTDC64446.2025.11158940}\n" +
      "}"
  };

  document.addEventListener("click", function (e) {
    var btn = e.target.closest(".copy-btn, .cite-btn, .contact-copy");
    if (!btn) return;
    e.preventDefault();
    var text = btn.classList.contains("cite-btn") ? BIBTEX[btn.getAttribute("data-cite")] : btn.getAttribute("data-copy");
    if (!text) return;
    copyText(text).then(function () {
      flash(btn, btn.classList.contains("cite-btn") ? '<i class="fas fa-check"></i> BibTeX copied' : '<i class="fas fa-check"></i> Copied, talk soon');
    }, function () { flash(btn, "Copy failed"); });
  });

  // --- Project details view ---
  // Shows a project card in an overlay with its long text (.card-more). Esc, backdrop or close button to dismiss.
  var openDetails;
  (function () {
    var modal, panel, closeBtn, bodyContainer, activeTrigger, release;

    function initModal() {
      if (modal) return;
      modal = document.createElement("div");
      modal.className = "qv-modal";
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-modal", "true");
      modal.setAttribute("aria-labelledby", "qvTitle");
      modal.innerHTML =
        '<div class="qv-backdrop"></div>' +
        '<div class="qv-panel">' +
          '<button type="button" class="qv-close" aria-label="Close"><i class="fas fa-xmark"></i></button>' +
          '<div class="qv-body"></div>' +
          '<div class="qv-actions" hidden></div>' +
        '</div>';
      document.body.appendChild(modal);
      panel = modal.querySelector(".qv-panel");
      closeBtn = modal.querySelector(".qv-close");
      bodyContainer = modal.querySelector(".qv-body");
      modal.querySelector(".qv-backdrop").addEventListener("click", closeQuickView);
      closeBtn.addEventListener("click", closeQuickView);

      document.addEventListener("keydown", function (e) {
        // Let the PDF viewer handle Esc first when it is open on top
        if (e.key === "Escape" && !document.querySelector(".pdf-modal.open")) closeQuickView();
      });
    }

    function closeQuickView() {
      if (!modal || !modal.classList.contains("open")) return;
      modal.classList.remove("open");
      release();
      bodyContainer.innerHTML = "";
      if (activeTrigger && activeTrigger.focus) activeTrigger.focus();
      activeTrigger = null;
    }

    openDetails = function (cardElement, triggerButton) {
      initModal();
      activeTrigger = triggerButton;
      bodyContainer.innerHTML = "";
      var clone = cardElement.cloneNode(true);
      clone.className += " qv-card";
      var title = clone.querySelector("h3, h4");
      if (title) title.id = "qvTitle";
      var opener = clone.querySelector(".card-details");
      if (opener) opener.remove();
      bodyContainer.appendChild(clone);
      // Links go in a bar pinned to the bottom of the overlay so they are always visible.
      var bar = panel.querySelector(".qv-actions");
      bar.innerHTML = "";
      var links = clone.querySelector(".project-links");
      if (links && links.children.length) {
        while (links.firstChild) bar.appendChild(links.firstChild);
        links.parentNode.removeChild(links);
        var first = bar.querySelector("a");
        if (first) first.classList.add("is-primary");
        bar.hidden = false;
      } else {
        bar.hidden = true;
      }
      modal.classList.add("open");
      addThumbHints(bodyContainer);
      release = holdPage(modal);
      panel.scrollTop = 0;
      closeBtn.focus();
    };
  })();

  // --- Project cards ---
  // Cards with more to say (.card-more, hidden by CSS while scripts run) get a Details button.
  // Clicking anywhere on such a card opens the same view; links inside still work directly.
  // The card itself is not role="button": that would hide its text and links from screen
  // readers and browser agents.
  document.querySelectorAll(".project-card .card-more").forEach(function (more) {
    var card = more.closest(".project-card");
    if (card.classList.contains("has-more")) return; // one button, however many long paragraphs
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "card-details";
    btn.innerHTML = '<i class="fas fa-circle-info" aria-hidden="true"></i> Details';
    btn.setAttribute("aria-label", "Details: " + card.querySelector("h3").textContent.trim());
    btn.addEventListener("click", function () { openDetails(card, btn); });
    card.querySelector(".project-links").appendChild(btn);
    card.classList.add("has-more");
  });
  function mainLink(card) {
    return card.querySelector(".project-links a") ||
      (card.closest(".qv-modal") ? card.closest(".qv-modal").querySelector(".qv-actions a") : null);
  }
  function addThumbHints(root) {
    (root || document).querySelectorAll(".project-card").forEach(function (card) {
      var thumb = card.querySelector(".project-thumb");
      var link = mainLink(card);
      if (!thumb || !link || card.querySelector(".thumb-hint")) return;
      card.classList.add("thumb-links");
      var hint = document.createElement("span");
      hint.className = "thumb-hint";
      hint.setAttribute("aria-hidden", "true");
      hint.innerHTML = '<i class="fas fa-arrow-up-right-from-square"></i> ' + link.textContent.trim();
      thumb.insertAdjacentElement("afterend", hint);
    });
  }
  addThumbHints();

  document.addEventListener("click", function (e) {
    var card = e.target.closest(".project-card");
    if (!card || e.target.closest("a, button") || String(window.getSelection())) return;
    // The picture opens the project's main link (card or details view)
    if (e.target.closest(".project-thumb")) {
      var link = mainLink(card);
      if (link) { e.preventDefault(); link.click(); return; }
    }
    if (card.classList.contains("has-more") && !card.closest(".qv-modal")) openDetails(card, card.querySelector(".card-details"));
  });

})(jQuery);
