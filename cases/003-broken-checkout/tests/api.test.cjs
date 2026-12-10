const test = require("node:test");
const assert = require("node:assert/strict");
const api = require("../solution/api.js");

test("successful mock response contains reservation identifier", async () => {
  const response = await api.createReservation(1, "ok");
  assert.equal(response.status, 201);
  assert.equal(response.ok, true);
  assert.match((await response.json()).reservationId, /^DEMO-\d+$/);
});
test("out of stock is a resolved unsuccessful response", async () => {
  const response = await api.createReservation(1, "sold-out");
  assert.equal(response.ok, false);
  assert.equal(response.status, 409);
});
test("offline rejects", async () => {
  await assert.rejects(api.createReservation(1, "offline"), /connection failure/);
});
test("unexpected payload lacks confirmation identifier", async () => {
  const response = await api.createReservation(1, "invalid");
  assert.equal(response.ok, true);
  assert.equal((await response.json()).reservationId, undefined);
});
test("mock rejects invalid quantities", async () => {
  for (const quantity of [0, 6, 1.5, NaN]) {
    assert.equal((await api.createReservation(quantity, "ok")).status, 400);
  }
});
