/* Point of Sale cart: add catalogue items as hidden line rows, update totals. */
(function () {
  "use strict";

  var body = document.getElementById("pos-lines");
  if (!body) return;
  var empty = document.getElementById("pos-empty");
  var form = document.getElementById("pos-form");
  var currency = (form && form.getAttribute("data-currency")) || "";

  function amount(value) {
    var number = parseFloat(value);
    return isNaN(number) ? 0 : number;
  }

  function cartRows() {
    return Array.prototype.slice
      .call(body.querySelectorAll("[data-line-row]"))
      .filter(function (row) {
        return !row.classList.contains("hidden") && row.querySelector("[data-line-quantity]");
      });
  }

  function recalc() {
    var total = 0;
    var rows = cartRows();
    rows.forEach(function (row) {
      var qty = amount(row.querySelector("[data-line-quantity]").value);
      var price = amount(row.getAttribute("data-price"));
      total += qty * price;
    });
    var totalEl = document.getElementById("pos-total");
    if (totalEl) totalEl.textContent = currency + " " + total.toFixed(2);
    if (empty) empty.hidden = rows.length > 0;
    var received = document.getElementById("pos-received");
    if (received && !received.dataset.touched) received.value = total ? total.toFixed(2) : "";
  }

  function addItem(button) {
    var kind = button.getAttribute("data-kind");
    var id = button.getAttribute("data-id");
    var name = button.getAttribute("data-name");
    var price = button.getAttribute("data-price");
    var row = document.createElement("tr");
    row.setAttribute("data-line-row", "");
    row.setAttribute("data-price", price);
    row.className = "border-b border-divider last:border-0";

    var nameCell = document.createElement("td");
    nameCell.className = "td";
    nameCell.textContent = name;

    var qtyCell = document.createElement("td");
    qtyCell.className = "td";
    var qty = document.createElement("input");
    qty.type = "number";
    qty.name = "line_quantity";
    qty.min = "0.01";
    qty.step = "0.01";
    qty.value = "1";
    qty.required = true;
    qty.className = "input h-10 w-20";
    qty.setAttribute("data-line-quantity", "");
    qty.setAttribute("aria-label", "Quantity for " + name);
    qtyCell.appendChild(qty);

    var priceCell = document.createElement("td");
    priceCell.className = "td money";
    priceCell.textContent = currency + " " + amount(price).toFixed(2);

    var removeCell = document.createElement("td");
    removeCell.className = "td text-right";
    var remove = document.createElement("button");
    remove.type = "button";
    remove.className = "btn-secondary btn-sm";
    remove.textContent = "Remove";
    remove.setAttribute("data-remove-cart", "");
    remove.setAttribute("aria-label", "Remove " + name);
    removeCell.appendChild(remove);

    var kindInput = document.createElement("input");
    kindInput.type = "hidden";
    kindInput.name = "line_kind";
    kindInput.value = kind;
    var idInput = document.createElement("input");
    idInput.type = "hidden";
    idInput.name = "line_id";
    idInput.value = id;

    row.appendChild(nameCell);
    row.appendChild(qtyCell);
    row.appendChild(priceCell);
    row.appendChild(removeCell);
    row.appendChild(kindInput);
    row.appendChild(idInput);
    body.appendChild(row);
    qty.focus();
    qty.select();
    recalc();
  }

  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!target || !target.closest) return;
    var adder = target.closest("[data-add-item]");
    if (adder) {
      addItem(adder);
      return;
    }
    var remover = target.closest("[data-remove-cart]");
    if (remover) {
      var row = remover.closest("[data-line-row]");
      if (row) row.remove();
      recalc();
    }
  });

  document.addEventListener("input", function (event) {
    if (event.target && event.target.matches && event.target.matches("[data-line-quantity]")) {
      recalc();
    }
  });

  var received = document.getElementById("pos-received");
  if (received) {
    received.addEventListener("input", function () {
      received.dataset.touched = "1";
    });
  }

  recalc();
})();
