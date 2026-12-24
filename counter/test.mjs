import { test } from "node:test";
import assert from "node:assert/strict";
import worker, { clean } from "./worker.js";

const env = () => {
  const rows = [];
  return { rows, ORIGINS: "https://heardly.pro", DB: { prepare: () => ({ bind: (...a) => ({ run: async () => rows.push(a) }) }) } };
};
const hit = (body, { origin = "https://heardly.pro", ua = "Mozilla/5.0 (iPhone)", method = "POST", path = "/hit" } = {}) =>
  new Request("https://w.dev" + path, { method, headers: { Origin: origin, "User-Agent": ua, "CF-Connecting-IP": "203.0.113.7" }, body: method === "POST" ? body : undefined });

test("a tagged visit is counted, and nothing about the person is stored", async () => {
  const e = env();
  const r = await worker.fetch(hit(JSON.stringify({ event: "visit", source: "instagram", medium: "profile", campaign: "shorts_ru", device: "phone", lang: "ru", email: "a@b.c" })), e);
  assert.equal(r.status, 204);
  assert.deepEqual(e.rows[0].slice(1), ["visit", "instagram", "profile", "shorts_ru", "phone", "ru"]);
  assert.ok(!JSON.stringify(e.rows).includes("203.0.113.7") && !JSON.stringify(e.rows).includes("a@b.c") && !JSON.stringify(e.rows).includes("iPhone"));
});
test("unknown values become other, so rows stay limited", () => {
  assert.equal(clean({ event: "visit", source: "zzz" + Math.random() }).source, "other");
  assert.equal(clean({ event: "visit" }).source, "direct");
  assert.equal(clean({ event: "drop table" }), null);
});
test("other sites, bots, junk and big bodies are not counted", async () => {
  const e = env(), ok = JSON.stringify({ event: "visit" });
  assert.equal((await worker.fetch(hit(ok, { origin: "https://evil.example" }), e)).status, 403);
  assert.equal((await worker.fetch(hit(ok, { ua: "Googlebot/2.1" }), e)).status, 204);
  assert.equal((await worker.fetch(hit("{"), e)).status, 400);
  assert.equal((await worker.fetch(hit(JSON.stringify({ event: "visit", x: "a".repeat(600) })), e)).status, 413);
  assert.equal((await worker.fetch(hit(null, { method: "GET" }), e)).status, 405);
  assert.equal(e.rows.length, 0);
});
