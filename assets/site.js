"use strict";

const menuButton = document.querySelector(".menu-toggle");
const primaryNav = document.querySelector("#primary-nav");

if (menuButton && primaryNav) {
  menuButton.addEventListener("click", () => {
    const expanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!expanded));
    primaryNav.classList.toggle("is-open", !expanded);
  });
}

for (const form of document.querySelectorAll("[data-lead-form]")) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const status = form.querySelector(".form-status");
    const data = new FormData(form);
    if (data.get("website")) {
      status.textContent = "The enquiry could not be prepared. Please call the business directly.";
      return;
    }

    const fields = [
      ["Name", "name"],
      ["Phone", "phone"],
      ["Email", "email"],
      ["Company", "company"],
      ["Project location", "location"],
      ["Required service", "service"],
      ["Industry", "industry"],
      ["Plot size / building area", "area"],
      ["Requirements", "requirements"],
      ["Expected starting date", "start_date"],
    ];
    const lines = fields
      .map(([label, key]) => [label, String(data.get(key) || "").trim()])
      .filter(([, value]) => value)
      .map(([label, value]) => `${label}: ${value}`);
    const message = `Project enquiry for PEB Steel Industrial Contractor\n${lines.join("\n")}`;
    const whatsappUrl = `https://wa.me/919442277471?text=${encodeURIComponent(message)}`;
    status.textContent = "WhatsApp is opening with your enquiry. Review the message and press Send to deliver it.";
    window.open(whatsappUrl, "_blank", "noopener,noreferrer");
  });
}

const calculator = document.querySelector("#calculator-form");
const result = document.querySelector("#estimate-result");
const actions = document.querySelector("#calculator-actions");
const whatsappLink = document.querySelector("#calc-whatsapp");

if (calculator && result && actions && whatsappLink) {
  calculator.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!calculator.reportValidity()) return;

    const data = new FormData(calculator);
    const length = Number(data.get("length"));
    const width = Number(data.get("width"));
    if (!Number.isFinite(length) || !Number.isFinite(width) || length <= 0 || width <= 0) {
      result.textContent = "Enter a valid length and width greater than zero.";
      actions.hidden = true;
      return;
    }

    const area = length * width;
    if (!Number.isFinite(area)) {
      result.textContent = "The calculated area is outside the supported range. Check the dimensions.";
      actions.hidden = true;
      return;
    }
    const pairs = [
      ["Project location", data.get("location")],
      ["Building type", data.get("building_type")],
      ["Dimensions", `${length} ft × ${width} ft`],
      ["Calculated floor area", `${new Intl.NumberFormat("en-IN", { maximumFractionDigits: 2 }).format(area)} sq ft`],
      ["Building height", data.get("height") ? `${data.get("height")} ft` : ""],
      ["Clear span", data.get("span") ? `${data.get("span")} ft` : ""],
      ["Roofing", data.get("roofing")],
      ["Wall cladding", data.get("cladding")],
      ["Foundation", data.get("foundation")],
      ["Flooring", data.get("flooring")],
      ["Mezzanine", data.get("mezzanine")],
      ["EOT crane", data.get("crane")],
      ["Solar roof load", data.get("solar")],
      ["Ventilation / skylights", data.get("ventilation")],
      ["Starting date", data.get("start_date")],
      ["Additional requirements", data.get("additional")],
    ].filter(([, value]) => value);

    result.innerHTML = `<p><strong>Calculated area:</strong> ${new Intl.NumberFormat("en-IN", { maximumFractionDigits: 2 }).format(area)} sq ft</p><p>Submit your project details to receive a customised quotation.</p><dl>${pairs.map(([label, value]) => `<dt>${escapeHtml(label)}</dt><dd>${escapeHtml(String(value))}</dd>`).join("")}</dl>`;
    const message = `PEB project enquiry\n${pairs.map(([label, value]) => `${label}: ${value}`).join("\n")}\n\nPlease share a customised quotation.`;
    whatsappLink.href = `https://wa.me/919442277471?text=${encodeURIComponent(message)}`;
    actions.hidden = false;
  });

  calculator.addEventListener("reset", () => {
    result.textContent = "Complete the inputs and select “Calculate Estimate”.";
    actions.hidden = true;
    whatsappLink.href = "#";
  });
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[character]);
}
