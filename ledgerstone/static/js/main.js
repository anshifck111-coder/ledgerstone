// Ledgerstone Advisors — small progressive-enhancement script
// Handles: mobile nav toggle, testimonial carousel auto-rotate.

document.addEventListener("DOMContentLoaded", function () {
  // ---- Mobile nav toggle ----
  var toggle = document.getElementById("navToggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var isOpen = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });

    // Close menu when a nav link is clicked (mobile)
    document.querySelectorAll(".main-nav a").forEach(function (link) {
      link.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // ---- Testimonial carousel ----
  var carousel = document.getElementById("testimonialCarousel");
  if (carousel) {
    var items = Array.prototype.slice.call(carousel.querySelectorAll(".testimonial"));
    var dots = Array.prototype.slice.call(document.querySelectorAll("#carouselDots .dot"));
    var current = 0;
    var intervalId;

    function show(index) {
      items.forEach(function (el, i) {
        el.classList.toggle("is-active", i === index);
      });
      dots.forEach(function (el, i) {
        el.classList.toggle("is-active", i === index);
      });
      current = index;
    }

    function next() {
      show((current + 1) % items.length);
    }

    function startAutoplay() {
      intervalId = setInterval(next, 6000);
    }

    dots.forEach(function (dot) {
      dot.addEventListener("click", function () {
        clearInterval(intervalId);
        show(parseInt(dot.getAttribute("data-index"), 10));
        startAutoplay();
      });
    });

    if (items.length > 1 && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      startAutoplay();
    }
  }
});
