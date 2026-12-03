// news-image-20261203: Thursday 3 December 2026 world news in one image.
// draw.py (PIL, no network) draws entry.png from scratch; this program copies
// it to the output directory. Node 22, standard library only.
//
//   python3 draw.py
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync, readFileSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

copyFileSync(source, target);

// Gate limits, checked locally so a bad picture is visible before submit:
// at most 1 MiB, at most 1024x1024 pixels, a whole PNG.
const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 32);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => head[i] === v);
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const problems: string[] = [];
if (!isPng) problems.push("entry.png is not a PNG");
if (bytes > 1048576) problems.push(`entry.png is ${bytes} bytes (max 1048576)`);
if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} (max 1024x1024)`);

if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exit(1);
}
console.log(`main.ts: copied entry.png (${bytes} bytes, ${width}x${height}) to ${target}`);
