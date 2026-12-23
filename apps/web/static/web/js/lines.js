/* Add/remove line rows on document forms (orders, printing, procurement). */
(function () {
  "use strict";

  function syncKind(select) {
    var row = select.closest("[data-line-row]");
    if (!row) return;
    var option = select.options[select.selectedIndex];
    var kind = option ? option.getAttribute("data-kind") : "";
    var input = row.querySelector("[data-kind-input]");
    if (input && kind) input.value = kind;
  }

  document.addEventListener("change", function (event) {
    var target = event.target;
    if (target && target.matches && target.matches("[data-line-row] select[name='line_id']")) {
      syncKind(target);
    }
  });

  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!target || !target.closest) return;
    var remove = target.closest("[data-remove-line]");
    if (remove) {
      var row = remove.closest("[data-line-row]");
      var rows = row ? row.parentElement : null;
      if (row && rows && rows.querySelectorAll("[data-line-row]").length > 1) {
        row.remove();
      }
      return;
    }
    var add = target.closest("[data-add-line]");
    if (add) {
      var template = document.querySelector(add.getAttribute("data-add-line"));
      var rowsEl = document.querySelector(add.getAttribute("data-rows"));
      if (!template || !rowsEl) return;
      var node = template.content.cloneNode(true);
      rowsEl.appendChild(node);
      var selects = rowsEl.querySelectorAll("[data-line-row] select[name='line_id']");
      var last = selects[selects.length - 1];
      if (last) last.focus();
    }
  });

  document.querySelectorAll("[data-line-row] select[name='line_id']").forEach(syncKind);
})();
