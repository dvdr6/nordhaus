/* NORDHAUS — site.js
   Progressive enhancement only: every page works without JavaScript. */
(function () {
  "use strict";

  const doc = document;
  doc.documentElement.classList.remove("no-js");
  doc.documentElement.classList.add("has-js");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* --- Header state ------------------------------------------------------ */
  const header = doc.querySelector(".hdr");
  if (header) {
    const onScroll = () => {
      header.classList.toggle("is-stuck", window.scrollY > 12);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* --- Mobile navigation sheet ------------------------------------------ */
  const burger = doc.querySelector(".hdr__burger");
  const sheet = doc.querySelector(".sheet");
  if (burger && sheet) {
    const setOpen = (open) => {
      burger.setAttribute("aria-expanded", String(open));
      sheet.classList.toggle("is-open", open);
      sheet.setAttribute("aria-hidden", String(!open));
      doc.body.style.overflow = open ? "hidden" : "";
    };
    burger.addEventListener("click", () => {
      setOpen(burger.getAttribute("aria-expanded") !== "true");
    });
    sheet.addEventListener("click", (e) => {
      if (e.target.closest("a")) setOpen(false);
    });
    doc.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && sheet.classList.contains("is-open")) setOpen(false);
    });
    window.matchMedia("(min-width: 861px)").addEventListener("change", (e) => {
      if (e.matches) setOpen(false);
    });
    setOpen(false);
  }

  /* --- Reveal on scroll -------------------------------------------------- */
  const targets = doc.querySelectorAll("[data-reveal]");
  if (targets.length && !reduceMotion && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }
    );
    targets.forEach((el) => io.observe(el));
  } else {
    targets.forEach((el) => el.classList.add("is-in"));
  }

  /* --- Collection filter ------------------------------------------------- */
  const filterBar = doc.querySelector("[data-filter-bar]");
  if (filterBar) {
    const chips = filterBar.querySelectorAll("[data-filter]");
    const items = doc.querySelectorAll("[data-category]");
    const countEl = doc.querySelector("[data-result-count]");

    const apply = (key) => {
      let shown = 0;
      items.forEach((item) => {
        const match = key === "all" || item.dataset.category === key;
        item.hidden = !match;
        if (match) shown += 1;
      });
      chips.forEach((chip) =>
        chip.setAttribute("aria-pressed", String(chip.dataset.filter === key))
      );
      if (countEl) {
        countEl.textContent =
          String(shown).padStart(2, "0") + (shown === 1 ? " piece" : " pieces");
      }
      if (history.replaceState) {
        const url = new URL(window.location.href);
        if (key === "all") url.searchParams.delete("type");
        else url.searchParams.set("type", key);
        history.replaceState(null, "", url);
      }
    };

    chips.forEach((chip) =>
      chip.addEventListener("click", () => apply(chip.dataset.filter))
    );

    const initial = new URL(window.location.href).searchParams.get("type");
    const valid = [...chips].map((c) => c.dataset.filter);
    apply(initial && valid.includes(initial) ? initial : "all");
  }

  /* --- Finish swatches (piece page) ------------------------------------- */
  doc.querySelectorAll("[data-swatches]").forEach((group) => {
    const out = doc.querySelector(group.dataset.swatches);
    group.querySelectorAll(".swatch").forEach((sw) => {
      sw.addEventListener("click", () => {
        group.querySelectorAll(".swatch").forEach((s) =>
          s.setAttribute("aria-pressed", String(s === sw))
        );
        if (out) out.textContent = sw.dataset.finish || sw.getAttribute("aria-label");
        const hidden = doc.querySelector("[data-finish-input]");
        if (hidden) hidden.value = sw.dataset.finish || "";
      });
    });
  });

  /* --- Gallery thumbnails ----------------------------------------------- */
  const mainImg = doc.querySelector("[data-gallery-main]");
  if (mainImg) {
    doc.querySelectorAll("[data-gallery-thumb]").forEach((thumb) => {
      thumb.addEventListener("click", () => {
        const img = thumb.querySelector("img");
        mainImg.src = thumb.dataset.full || img.src;
        mainImg.alt = img.alt;
        doc.querySelectorAll("[data-gallery-thumb]").forEach((t) =>
          t.setAttribute("aria-current", String(t === thumb))
        );
      });
    });
  }

  /* --- Enquiry form → mail client (no server on a static site) ---------- */
  doc.querySelectorAll("[data-enquiry-form]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const lines = [];
      const subject = data.get("piece")
        ? "Enquiry — " + data.get("piece")
        : "Enquiry — Nordhaus";
      data.forEach((value, key) => {
        if (key === "subject" || key === "piece") return;
        if (String(value).trim()) lines.push(key + ": " + value);
      });
      const body = encodeURIComponent(lines.join("\n"));
      window.location.href =
        "mailto:" +
        (form.dataset.enquiryForm || "studio@nordhaus.dk") +
        "?subject=" +
        encodeURIComponent(subject) +
        "&body=" +
        body;
      const note = form.querySelector("[data-form-note]");
      if (note) {
        note.textContent =
          "Your mail client should be opening. If nothing happens, write to studio@nordhaus.dk.";
      }
    });
  });

  /* --- Print spec sheet ------------------------------------------------- */
  doc.querySelectorAll("[data-print]").forEach((btn) => {
    btn.addEventListener("click", () => window.print());
  });

  /* --- Footer year ------------------------------------------------------ */
  doc.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = String(new Date().getFullYear());
  });
})();
