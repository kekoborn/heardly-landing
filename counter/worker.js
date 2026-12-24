/**
 * heardly-visits: счётчик заходов и нажатий «Скачать» на heardly.pro.
 *
 * Хранит только количество: день, событие, откуда пришли, телефон или компьютер, язык.
 * Не читает и не хранит IP, не ставит cookie, не различает людей. Отдельный Worker со своей базой D1:
 * лицензии и оплата (heardly-api) от него не зависят.
 */
const EVENTS = ["visit", "download", "phone", "send"];
const SOURCES = ["youtube", "instagram", "tiktok", "telegram", "threads", "x", "facebook", "vk", "google", "yandex", "bing", "duckduckgo", "chatgpt",
  "claude", "perplexity", "github", "habr", "vc", "dzen", "devto", "medium", "reddit", "producthunt", "referral", "phone", "direct", "site"];
const MEDIUMS = ["profile", "send", "article", "invite"];
const CAMPAIGNS = ["shorts_ru", "shorts_en"];
const BOT = /bot|crawl|spider|slurp|preview|headless|lighthouse|facebookexternalhit/i;

const pick = (value, list, other) => (list.includes(value) ? value : value ? other : "");

/** Из присланного остаются только значения из списков: базу нельзя засорить чужими строками. */
export function clean(body) {
  const event = String(body?.event || "");
  if (!EVENTS.includes(event)) return null;
  const s = (k) => String(body[k] || "").toLowerCase();
  return {
    event,
    source: pick(s("source"), SOURCES, "other") || "direct",
    medium: pick(s("medium"), MEDIUMS, "other"),
    campaign: pick(s("campaign"), CAMPAIGNS, "other"),
    device: s("device") === "phone" ? "phone" : "desktop",
    lang: s("lang") === "ru" ? "ru" : "en",
  };
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const allowed = env.ORIGINS.split(",").includes(origin);
    const headers = { "Access-Control-Allow-Origin": allowed ? origin : "null", "Vary": "Origin", "Cache-Control": "no-store" };
    const done = (status) => new Response(null, { status, headers });
    if (new URL(request.url).pathname !== "/hit") return done(404);
    if (request.method !== "POST") return done(405);
    if (!allowed) return done(403);
    if (BOT.test(request.headers.get("User-Agent") || "")) return done(204);
    const text = await request.text();
    if (text.length > 500) return done(413);
    let row = null;
    try { row = clean(JSON.parse(text)); } catch (e) {}
    if (!row) return done(400);
    await env.DB.prepare(
      "INSERT INTO hits (day, event, source, medium, campaign, device, lang, n) VALUES (?, ?, ?, ?, ?, ?, ?, 1) " +
      "ON CONFLICT (day, event, source, medium, campaign, device, lang) DO UPDATE SET n = n + 1"
    ).bind(new Date().toISOString().slice(0, 10), row.event, row.source, row.medium, row.campaign, row.device, row.lang).run();
    return done(204);
  },
};
