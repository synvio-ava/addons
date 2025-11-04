/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { NavBar } from "@web/webclient/navbar/navbar";

// Replace Odoo logo images with Synvio logo
patch(NavBar.prototype, {
  setup() {
    // Call parent setup if it exists
    if (super.setup) {
      super.setup();
    }

    // Replace all Odoo logo images after component setup
    setTimeout(() => {
      const logoImages = document.querySelectorAll(
        'img[src*="odoo_logo"], .o_logo img'
      );
      logoImages.forEach((img) => {
        if (img.src && img.src.includes("odoo_logo")) {
          img.src = "/synvio_styling/static/src/img/logo.svg";
          img.alt = "Synvio Logo";
        }
      });
    }, 100);
  },
});

// Additional observer for dynamically loaded logos
const observer = new MutationObserver((mutations) => {
  mutations.forEach((mutation) => {
    if (mutation.addedNodes.length) {
      mutation.addedNodes.forEach((node) => {
        if (node.nodeType === 1) {
          // Element node
          const images = node.querySelectorAll
            ? node.querySelectorAll('img[src*="odoo_logo"]')
            : [];
          images.forEach((img) => {
            img.src = "/synvio_styling/static/src/img/logo.svg";
            img.alt = "Synvio Logo";
          });
        }
      });
    }
  });
});

// Start observing for dynamic changes only when document is ready
const startObserver = () => {
  if (document.body) {
    observer.observe(document.body, {
      childList: true,
      subtree: true,
    });
  } else {
    setTimeout(startObserver, 100);
  }
};

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", startObserver);
} else {
  startObserver();
}
