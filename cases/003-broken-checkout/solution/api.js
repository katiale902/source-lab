/* Local deterministic simulation of a fetch-like API. No real network or orders. */
(function (root) {
  "use strict";
  let calls = 0;
  function createReservation(quantity, scenario) {
    calls += 1;
    return new Promise((resolve, reject) => {
      setTimeout(() => {
        if (scenario === "offline") return reject(new Error("Simulated connection failure"));
        if (!Number.isInteger(quantity) || quantity < 1 || quantity > 5) {
          return resolve({ ok: false, status: 400, json: async () => ({ error: "Invalid quantity" }) });
        }
        if (scenario === "sold-out") return resolve({ ok: false, status: 409, json: async () => ({ error: "Out of stock" }) });
        if (scenario === "invalid") return resolve({ ok: true, status: 200, json: async () => ({ unexpected: true }) });
        return resolve({ ok: true, status: 201, json: async () => ({ reservationId: "DEMO-" + calls }) });
      }, 450);
    });
  }
  const api = { createReservation, getCallCount: () => calls };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.mockApi = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
