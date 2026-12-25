// node habit-rpg/tools/bake.mjs  ->  regenera art/*.png desde tools/source.mjs
import { createRequire } from "node:module";
import { writeFileSync } from "node:fs";
import { people, pine, scene } from "./source.mjs";
const { chromium } = createRequire(import.meta.url)("playwright");
const SIZE = { heroe: 48, ermitana: 48 }, out = (n) => new URL(`../art/${n}.png`, import.meta.url);
const jobs = Object.entries(people).map(([name, svg]) => ({ name, svg: svg.replace("0 0 200 200", "-5 -6 210 210"), w: SIZE[name] || 56, h: SIZE[name] || 56, outline: true }));
[[60, "#3b7b73", "#2c6460"], [78, "#2c6863", "#1f514e"]].forEach(([h, a, b], i) => jobs.push({ name: `pino${i}`, svg: `<svg viewBox="0 0 48 84">${pine(24, 82, h, a, b)}</svg>`, w: 16, h: 28, outline: true }));
const dusk = ["#1c4a5a", "#2d6f78", "#5d9089", "#b5a78f", "#f5bd9d"], blood = ["#33172f", "#5b2540", "#8f3a4c", "#c65a55", "#e8745a"];
for (let f = 0; f < 5; f++) for (const alt of [false, true]) jobs.push({ name: `camp${f}${alt ? "b" : "a"}`, svg: scene("camp", f, alt), w: 180, h: 180, sky: dusk });
jobs.push({ name: "fight", svg: scene("fight"), w: 180, h: 180, sky: dusk }, { name: "boss", svg: scene("boss"), w: 180, h: 180, sky: blood });
jobs.push({ name: "map", svg: '<svg viewBox="0 0 8 368"></svg>', w: 8, h: 368, sky: ["#4a2740", "#3d4a58", "#2f6f6b", "#26605d", "#1a504d", "#174846"], skyEnd: 1 });

const browser = await chromium.launch(), page = await browser.newPage();
for (const job of jobs) {
  const url = await page.evaluate(async ({ svg, w, h, outline, sky, skyEnd }) => {
    const K = 8, img = new Image(), hex = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
    img.src = "data:image/svg+xml," + encodeURIComponent(svg.replace("<svg", `<svg xmlns="http://www.w3.org/2000/svg" width="${w * K}" height="${h * K}" shape-rendering="crispEdges"`));
    await img.decode();
    const big = new OffscreenCanvas(w * K, h * K).getContext("2d"); big.drawImage(img, 0, 0);
    const src = big.getImageData(0, 0, w * K, h * K).data, total = new Map();
    const col = (i) => (src[i + 3] < 128 ? -1 : (src[i] << 16) | (src[i + 1] << 8) | src[i + 2]);
    for (let i = 0; i < src.length; i += 4) { const c = col(i); if (c >= 0) total.set(c, (total.get(c) || 0) + 1); }
    const area = w * h * K * K, grid = new Int32Array(w * h).fill(-1);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { // gana el color con más peso; los detalles pequeños pesan más
      const votes = new Map();
      for (let j = 0; j < K; j++) for (let i = 0; i < K; i++) {
        const c = col(((y * K + j) * w * K + x * K + i) * 4), small = outline && c >= 0 && total.get(c) < area * 0.012 ? 1.7 : 1;
        votes.set(c, (votes.get(c) || 0) + small);
      }
      grid[y * w + x] = [...votes].sort((a, b) => b[1] - a[1])[0][0];
    }
    const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
    const g = cv.getContext("2d"), put = g.createImageData(w, h), B = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const at = (a, b) => a >= 0 && b >= 0 && a < w && b < h && grid[b * w + a] >= 0;
      let c = grid[y * w + x], rgb = c >= 0 ? [c >> 16, (c >> 8) & 255, c & 255] : null;
      if (!rgb && outline && (at(x - 1, y) || at(x + 1, y) || at(x, y - 1) || at(x, y + 1))) rgb = [11, 28, 32];
      if (!rgb && sky) { // cielo en bandas con tramado
        const t = Math.min(1, y / (h * (skyEnd || 0.78))) * (sky.length - 1), k = Math.floor(t), d = (B[(y % 4) * 4 + (x % 4)] + 0.5) / 16;
        rgb = hex(sky[Math.min(sky.length - 1, k + (t - k > 0.3 + d * 0.4 ? 1 : 0))]);
      }
      if (rgb) put.data.set([...rgb, 255], (y * w + x) * 4);
    }
    g.putImageData(put, 0, 0);
    return cv.toDataURL("image/png");
  }, job);
  writeFileSync(out(job.name), Buffer.from(url.split(",")[1], "base64"));
}
await browser.close();
