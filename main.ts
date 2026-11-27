/**
 * news-image-20261127 v3 entrypoint.
 *
 * Copies the pre-rendered front page (entry.png, produced by render.py)
 * into MAKEFUN_OUTPUT_DIR, verifying it is a real PNG/JPEG first.
 * Node standard library only. Deterministic: the output bytes are exactly
 * the input bytes, so repeated runs write identical files.
 */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { createHash } from "node:crypto";

const SOURCE_FILE = join(import.meta.dirname, "entry.png");
const MAX_BYTES = 1048576; // 1 MiB, the competition limit

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const JPEG_MAGIC = Buffer.from([0xff, 0xd8, 0xff]);

function fail(message: string): never {
  console.error(`entrypoint: ${message}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  fail("MAKEFUN_OUTPUT_DIR is not set");
}

let image: Buffer;
try {
  image = readFileSync(SOURCE_FILE);
} catch (err) {
  fail(`cannot read ${SOURCE_FILE}: ${(err as Error).message}`);
}

if (image.length === 0) {
  fail(`${SOURCE_FILE} is empty`);
}
if (image.length > MAX_BYTES) {
  fail(`${SOURCE_FILE} is ${image.length} bytes, over the ${MAX_BYTES} byte limit`);
}

const isPng = image.length >= PNG_MAGIC.length &&
  image.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC);
const isJpeg = image.length >= JPEG_MAGIC.length &&
  image.subarray(0, JPEG_MAGIC.length).equals(JPEG_MAGIC);
if (!isPng && !isJpeg) {
  fail(`${SOURCE_FILE} has neither PNG nor JPEG magic bytes`);
}

mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.png");
try {
  writeFileSync(outPath, image);
} catch (err) {
  fail(`cannot write ${outPath}: ${(err as Error).message}`);
}

// Round-trip check: what landed on disk must be byte-identical.
const written = readFileSync(outPath);
if (!written.equals(image)) {
  fail(`${outPath} does not match ${SOURCE_FILE} after write`);
}

const sha256 = createHash("sha256").update(image).digest("hex");
console.log(
  `entrypoint: wrote ${outPath} (${image.length} bytes, ` +
  `${isPng ? "PNG" : "JPEG"}, sha256 ${sha256})`,
);
