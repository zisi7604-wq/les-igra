import { getStore } from "@netlify/blobs";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
const htmlPath = resolve(here, "../../index.html");
const store = getStore("les-miry-world");
const fresh = () => ({ seed: Math.floor(Math.random()*2147483646)+1, edits: {}, chests: {}, players: {}, clock: 60, log: [], online: {}, pendingHits: {}, boot: "netlify-world-v1" });
export default async () => {
  let state = await store.get("state", { type: "json" });
  if (!state) { state = fresh(); await store.setJSON("state", state); }
  const html = await readFile(htmlPath, "utf8");
  const sid = crypto.randomUUID().replaceAll("-", "").slice(0,12);
  const data = { edits: state.edits, chests: state.chests, clock: state.clock, ...(state.players[sid] || {}) };
  const world = JSON.stringify({ seed: state.seed, seq: state.log.length, data }).replaceAll("<", "\\u003c");
  const body = html.replace("/*WORLD*/null", world);
  return new Response(body, { headers: { "content-type": "text/html; charset=utf-8", "set-cookie": `uid=${sid}; Max-Age=315360000; Path=/; SameSite=Lax; Secure` } });
};
