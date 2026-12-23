(() => {
  const root = document.querySelector("[data-idle-lock-seconds]");
  if (!root) return;

  const lockSeconds = Number(root.dataset.idleLockSeconds || "0");
  if (!(lockSeconds > 0)) return;

  const banner = document.getElementById("session-warning");
  const countdown = document.getElementById("session-countdown");
  const stay = document.getElementById("session-stay");
  const warningLead = Math.min(60, Math.max(1, Math.floor(lockSeconds / 4)));
  const pingEveryMs = Math.max(10000, Math.min(60000, Math.floor(lockSeconds * 500)));

  let lastActivity = Date.now();
  let lastPing = Date.now();
  let warningShown = false;

  const csrfToken = () => {
    const match = document.cookie
      .split("; ")
      .find((row) => row.startsWith("csrftoken="));
    return match ? decodeURIComponent(match.split("=").slice(1).join("=")) : "";
  };

  const keepAlive = async () => {
    lastPing = Date.now();
    try {
      await fetch(root.dataset.keepaliveUrl, {
        method: "POST",
        credentials: "same-origin",
        headers: { "X-CSRFToken": csrfToken() },
      });
    } catch (_) {
      // Network errors are retried on the next activity ping.
    }
  };

  const hideWarning = () => {
    if (banner) banner.hidden = true;
    warningShown = false;
  };

  const markActive = () => {
    lastActivity = Date.now();
    if (warningShown) hideWarning();
    if (Date.now() - lastPing > pingEveryMs) keepAlive();
  };

  ["pointerdown", "keydown", "touchstart", "scroll"].forEach((name) => {
    window.addEventListener(name, markActive, { passive: true });
  });

  if (stay) {
    stay.addEventListener("click", () => {
      lastActivity = Date.now();
      hideWarning();
      keepAlive();
    });
  }

  const tick = () => {
    const remaining = lockSeconds - (Date.now() - lastActivity) / 1000;
    if (remaining <= 0) {
      // Reloading lets the server middleware validate the idle state and
      // redirect to the lock screen if the session has expired.
      window.location.reload();
      return;
    }
    if (remaining <= warningLead && banner) {
      if (!warningShown) {
        warningShown = true;
        banner.hidden = false;
      }
      if (countdown) {
        countdown.textContent = String(Math.max(1, Math.ceil(remaining)));
      }
    }
  };

  if (banner) {
    window.setInterval(tick, 1000);
    tick();
  }
})();
