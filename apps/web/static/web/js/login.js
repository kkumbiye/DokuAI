(() => {
  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // --- Brand wordmark motion (Web Animations API) -------------------------
  const wordmark = document.querySelector(".wordmark");
  const rule = document.querySelector(".rule");
  const EASE = "cubic-bezier(0.23, 1, 0.32, 1)";

  if (wordmark && rule && typeof wordmark.animate === "function") {
    const text = wordmark.textContent.trim();
    wordmark.setAttribute("aria-label", text);
    wordmark.textContent = "";

    const letters = Array.from(text, (char) => {
      const span = document.createElement("span");
      span.className = "letter";
      span.textContent = char === " " ? "\u00A0" : char;
      span.setAttribute("aria-hidden", "true");
      wordmark.appendChild(span);
      return span;
    });

    const letterKeyframes = prefersReducedMotion
      ? [{ opacity: 0 }, { opacity: 1 }]
      : [
          { opacity: 0, transform: "translateY(22px)" },
          { opacity: 1, transform: "translateY(0)" },
        ];
    const ruleKeyframes = prefersReducedMotion
      ? [{ opacity: 0 }, { opacity: 1 }]
      : [
          { opacity: 0, transform: "scaleX(0)" },
          { opacity: 1, transform: "scaleX(1)" },
        ];

    const letterDuration = prefersReducedMotion ? 220 : 600;
    const letterDelay = prefersReducedMotion ? 0 : 120;
    const stagger = prefersReducedMotion ? 0 : 55;

    letters.forEach((letter, index) => {
      letter.animate(letterKeyframes, {
        duration: letterDuration,
        delay: letterDelay + index * stagger,
        easing: EASE,
        fill: "both",
      });
    });

    rule.animate(ruleKeyframes, {
      duration: prefersReducedMotion ? 220 : 420,
      delay: prefersReducedMotion ? 0 : letterDelay + letters.length * stagger + 80,
      easing: EASE,
      fill: "both",
    });
  }

  // --- Password visibility toggle -----------------------------------------
  const password = document.getElementById("password");
  const toggle = document.getElementById("password-toggle");

  if (password && toggle) {
    toggle.hidden = false;
    const eye = toggle.querySelector(".icon-eye");
    const eyeOff = toggle.querySelector(".icon-eye-off");

    toggle.addEventListener("click", () => {
      const reveal = password.type === "password";
      password.type = reveal ? "text" : "password";
      toggle.setAttribute("aria-pressed", String(reveal));
      toggle.setAttribute("aria-label", reveal ? "Hide password" : "Show password");
      if (eye) eye.classList.toggle("hidden", reveal);
      if (eyeOff) eyeOff.classList.toggle("hidden", !reveal);
      password.focus({ preventScroll: true });
    });
  }

  // --- Login form: loading state and accessible validation state ----------
  const form = document.getElementById("login-form");
  const submit = document.getElementById("login-submit");

  if (form) {
    // Disable only after a valid submission, so native validation still runs.
    form.addEventListener("submit", (event) => {
      if (!form.checkValidity()) {
        return;
      }
      if (submit) {
        submit.disabled = true;
        submit.setAttribute("aria-busy", "true");
        const label = submit.querySelector(".submit-label");
        if (label) {
          label.textContent = submit.dataset.loadingLabel || "Signing in…";
        }
      }
    });

    // Keep aria-invalid in sync with the native :user-invalid state. Server
    // errors (rendered as aria-invalid="true") are left alone until edited.
    const fields = Array.from(
      form.querySelectorAll("input:not([type=hidden])")
    );
    const serverInvalid = new WeakSet(
      fields.filter((field) => field.getAttribute("aria-invalid") === "true")
    );

    const syncField = (field) => {
      if (serverInvalid.has(field)) return;
      field.setAttribute("aria-invalid", String(field.matches(":user-invalid")));
    };

    fields.forEach((field) => {
      if (field.getAttribute("aria-invalid") !== "true") {
        field.setAttribute("aria-invalid", "false");
      }
      field.addEventListener("blur", () => syncField(field));
      field.addEventListener("input", () => {
        if (serverInvalid.has(field) && field.value.trim() !== "") {
          serverInvalid.delete(field);
          field.setAttribute("aria-invalid", "false");
          field.removeAttribute("aria-describedby");
        }
        syncField(field);
      });
    });

    form.addEventListener(
      "invalid",
      (event) => {
        const field = event.target;
        if (!serverInvalid.has(field)) {
          field.setAttribute("aria-invalid", "true");
        }
      },
      true
    );
  }
})();
