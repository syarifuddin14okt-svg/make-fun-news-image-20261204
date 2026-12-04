// make-fun-news-image-20261204 — entrypoint (Node 22, standard library only).
//
// The entry is the front page in entry.png, drawn for Friday 4 December
// 2026: Kim arrives in Beijing, tsunami warning after a 7.5 quake off
// Alaska, India passes women's reservation bills, Nvidia's chief grilled
// at the US Senate, the strongest El Nino ever, UAE quits the Sudan Quad,
// plus an IN BRIEF strip. This program copies that finished image to the
// grader's output folder, so both runs write the same bytes.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// then run it twice into two folders and compare the sha256 sums.

import { createHash } from "node:crypto";
import {
  chmodSync,
  copyFileSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// Gate the source before copying: it must be a whole PNG, at most
// 1024x1024 pixels and at most 1 MiB, or the entry would fail the
// scorer's gate. Fail loudly here instead of shipping an invalid image.
const bytes = readFileSync(source);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG (bad magic bytes)");
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
const sourceHash = createHash("sha256").update(bytes).digest("hex");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
chmodSync(target, 0o644);

// The copy must be exact: same byte count and same hash as the image
// in the repo, so both grader runs write the same bytes.
const copied = statSync(target).size;
const copiedHash = createHash("sha256").update(readFileSync(target)).digest("hex");
if (copied !== bytes.length || copiedHash !== sourceHash) {
  throw new Error(
    `copy mismatch: ${target} is ${copied} bytes (sha256 ${copiedHash}), ` +
      `entry.png is ${bytes.length} bytes (sha256 ${sourceHash})`,
  );
}

console.log(`copied entry.png -> ${target} (${copied} bytes, sha256 ${sourceHash})`);
