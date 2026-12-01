// Tiny Robot Coffee Buddy Art Jam — entrypoint.
//
// Copies the pre-generated entry.png (built by gen.py) into OUTPUT_DIR
// as entry.png and verifies the result is a valid PNG.
//
// Usage:  OUTPUT_DIR=/output node main.ts
// (OUTPUT_DIR defaults to /output.)

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join, resolve } from "node:path";

const OUTPUT_DIR = process.env.OUTPUT_DIR ?? "/output";
const SOURCE = resolve(import.meta.dirname, "entry.png");
const DEST = join(OUTPUT_DIR, "entry.png");

// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

if (!existsSync(SOURCE)) {
  fail(`entry.png not found next to main.ts (looked at ${SOURCE}); run "python3 gen.py" first.`);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
copyFileSync(SOURCE, DEST);

if (!existsSync(DEST)) {
  fail(`copy failed: ${DEST} does not exist after copying.`);
}

const bytes = readFileSync(DEST);
if (bytes.length < PNG_MAGIC.length || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail(`${DEST} is not a valid PNG (bad magic bytes).`);
}
if (bytes.length > 1_048_576) {
  fail(`${DEST} is ${bytes.length} bytes, over the 1 MiB limit.`);
}
// Validate the PNG dimensions from the IHDR chunk (bytes 16-23, big-endian):
// the gate requires at most 1024x1024, and this entry is exactly 1024x1024.
if (bytes.length < 24 || bytes.toString("ascii", 12, 16) !== "IHDR") {
  fail(`${DEST} has no IHDR chunk; not a well-formed PNG.`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  fail(`${DEST} is ${width}x${height}, expected exactly 1024x1024.`);
}

const size = statSync(DEST).size;
console.log(`wrote ${DEST} (${size} bytes, valid ${width}x${height} PNG)`);
