(() => {
  "use strict";
  const form = document.getElementById("checkout");
  const button = document.getElementById("submit");
  const status = document.getElementById("status");
  const calls = document.getElementById("calls");
  let pending = false;

  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (pending) return;
    const quantity = Number(document.getElementById("quantity").value);
    const scenario = document.getElementById("scenario").value;
    if (!Number.isInteger(quantity) || quantity < 1 || quantity > 5) {
      status.textContent = "Choose a whole number from 1 to 5.";
      return;
    }
    pending = true;
    button.disabled = true;
    status.textContent = "Reserving…";
    try {
      const request = mockApi.createReservation(quantity, scenario);
      calls.textContent = String(mockApi.getCallCount());
      const response = await request;
      if (!response.ok) {
        status.textContent = response.status === 409 ? "Out of stock. No reservation made." : "Reservation rejected. Check your quantity.";
        return;
      }
      const data = await response.json();
      if (typeof data.reservationId !== "string" || !data.reservationId) {
        status.textContent = "Unexpected response. Reservation not confirmed.";
        return;
      }
      status.textContent = "Reservation confirmed: " + data.reservationId;
    } catch {
      status.textContent = "Connection failed. Reservation not confirmed.";
    } finally {
      pending = false;
      button.disabled = false;
    }
  });
})();
