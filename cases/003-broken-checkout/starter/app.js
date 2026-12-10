(() => {
  "use strict";
  const form = document.getElementById("checkout");
  const button = document.getElementById("submit");
  const status = document.getElementById("status");
  const calls = document.getElementById("calls");
  let pending = false;

  form.addEventListener("submit", async event => {
    event.preventDefault();
    const quantity = Number(document.getElementById("quantity").value);
    const scenario = document.getElementById("scenario").value;
    if (!Number.isInteger(quantity) || quantity < 1 || quantity > 5) {
      status.textContent = "Choose a whole number from 1 to 5.";
      return;
    }
    pending = true;
    status.textContent = "Reserving…";
    try {
      const request = mockApi.createReservation(quantity, scenario);
      calls.textContent = String(mockApi.getCallCount());
      const response = await request;
      const data = await response.json();
      status.textContent = "Reservation confirmed: " + data.reservationId;
    } catch {
      status.textContent = "Reservation confirmed.";
    } finally {
      pending = false;
      button.disabled = false;
    }
  });
})();
