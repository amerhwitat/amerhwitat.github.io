(() => {
  "use strict";
  const bars = [
    ...document.querySelectorAll("[data-draggable-taskbar]")
  ];
  for (const bar of bars) {
    if (bar.dataset.dragReady === "true") continue;
    bar.dataset.dragReady = "true";
    bar.classList.add("is-draggable-taskbar");
    const key = "desktop-taskbar-position:" + (bar.dataset.draggableTaskbar || location.pathname);
    try {
      const saved = JSON.parse(localStorage.getItem(key) || "null");
      if (saved && Number.isFinite(saved.x) && Number.isFinite(saved.y)) {
        bar.style.left = saved.x + "px";
        bar.style.top = saved.y + "px";
        bar.style.right = "auto";
        bar.style.bottom = "auto";
        bar.style.transform = "none";
      }
      if (saved && saved.orientation === "vertical") bar.classList.add("is-vertical");
    } catch (_) {}
    let drag = null;
    bar.addEventListener("pointerdown", event => {
      if (event.button !== 0 || event.target.closest("input,textarea,select")) return;
      const rect = bar.getBoundingClientRect();
      drag = { id: event.pointerId, startX: event.clientX, startY: event.clientY,
        left: rect.left, top: rect.top, moved: false };
    });
    document.addEventListener("pointermove", event => {
      if (!drag || event.pointerId !== drag.id) return;
      const dx = event.clientX - drag.startX, dy = event.clientY - drag.startY;
      if (!drag.moved && Math.hypot(dx, dy) < 7) return;
      drag.moved = true;
      event.preventDefault();
      const x = Math.max(8, Math.min(innerWidth - bar.offsetWidth - 8, drag.left + dx));
      const y = Math.max(8, Math.min(innerHeight - bar.offsetHeight - 8, drag.top + dy));
      bar.style.left = x + "px"; bar.style.top = y + "px";
      bar.style.right = "auto"; bar.style.bottom = "auto"; bar.style.transform = "none";
      const vertical = x < 32 || innerWidth - (x + bar.offsetWidth) < 32;
      bar.classList.toggle("is-vertical", vertical);
    }, { passive: false });
    document.addEventListener("pointerup", event => {
      if (!drag || event.pointerId !== drag.id) return;
      if (drag.moved) {
        const rect = bar.getBoundingClientRect();
        try { localStorage.setItem(key, JSON.stringify({
          x: Math.round(rect.left), y: Math.round(rect.top),
          orientation: bar.classList.contains("is-vertical") ? "vertical" : "horizontal"
        })); } catch (_) {}
        bar.dataset.suppressClick = "true";
        setTimeout(() => { delete bar.dataset.suppressClick; }, 0);
      }
      drag = null;
    });
    bar.addEventListener("click", event => {
      if (bar.dataset.suppressClick === "true") {
        event.preventDefault(); event.stopPropagation();
      }
    }, true);
    bar.addEventListener("keydown", event => {
      if (event.altKey && event.key.startsWith("Arrow")) {
        event.preventDefault();
        const step = 24, rect = bar.getBoundingClientRect();
        const x = Math.max(8, Math.min(innerWidth - bar.offsetWidth - 8,
          rect.left + (event.key === "ArrowLeft" ? -step : event.key === "ArrowRight" ? step : 0)));
        const y = Math.max(8, Math.min(innerHeight - bar.offsetHeight - 8,
          rect.top + (event.key === "ArrowUp" ? -step : event.key === "ArrowDown" ? step : 0)));
        bar.style.left = x + "px"; bar.style.top = y + "px";
        bar.style.right = "auto"; bar.style.bottom = "auto"; bar.style.transform = "none";
        bar.classList.toggle("is-vertical", x < 32 || innerWidth - (x + bar.offsetWidth) < 32);
      }
    });
    bar.tabIndex = bar.tabIndex >= 0 ? bar.tabIndex : 0;
    bar.setAttribute("aria-label", (bar.getAttribute("aria-label") || "Desktop taskbar") +
      ". Drag to move; dock vertically at either screen edge. Alt plus arrow keys also move it.");
  }
})();