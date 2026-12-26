const form = document.querySelector("form");
const money = new Intl.NumberFormat("en-IN", {style: "currency", currency: "INR"});

function show(id, value) {
  document.getElementById(id).textContent = value;
}

function setFieldError(input, message) {
  const error = document.getElementById(input.id + "-error");
  input.setAttribute("aria-invalid", message ? "true" : "false");
  error.textContent = message;
}

function update() {
  const [distance, mileage, price, people] = Array.from(
    form.querySelectorAll("input"), input => input.valueAsNumber
  );
  const validations = [
    [document.getElementById("distance"), distance, "Enter a distance greater than 0."],
    [document.getElementById("mileage"), mileage, "Enter a fuel economy greater than 0."],
    [document.getElementById("price"), price, "Enter a fuel price greater than 0."],
    [document.getElementById("people"), people, "Enter at least 1 traveller."]
  ];
  let invalid = false;

  for (const [input, value, message] of validations) {
    const fieldInvalid = !Number.isFinite(value) || value <= 0 ||
      (input.id === "people" && !Number.isInteger(value));
    setFieldError(input, fieldInvalid ? message : "");
    if (fieldInvalid) invalid = true;
  }

  if (invalid) {
    for (const id of ["share", "fuel", "total"]) show(id, "—");
    show("note", "Check the highlighted fields.");
    return;
  }

  const litres = distance / mileage;
  const total = litres * price;
  show("share", money.format(total / people));
  show("fuel", litres.toFixed(2) + " L");
  show("total", money.format(total));
  show("note", people === 1 ? "Solo trip" : "Split equally between " + people + " travellers");
}

form.addEventListener("input", update);
form.addEventListener("reset", () => setTimeout(update, 0));
form.addEventListener("submit", event => event.preventDefault());
update();
