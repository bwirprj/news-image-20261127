// make.fun program entry for "Sum up 27 November's world news in one image".
// The poster lives in this repository as entry.png. At grading time there is
// no network and only the Node standard library, so this program copies the
// committed file into the output directory and verifies its PNG header.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const destination = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(destination, { recursive: true });

const imagePath = join(destination, "entry.png");
copyFileSync(new URL("./entry.png", import.meta.url), imagePath);

const raw = readFileSync(imagePath);
const signature = raw.subarray(0, 8).toString("hex");
if (signature !== "89504e470d0a1a0a") {
  throw new Error("entry.png is not a PNG");
}

const width = raw.readUInt32BE(16);
const height = raw.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error("entry.png exceeds 1024 by 1024");
}

console.log(`poster ${raw.length} bytes ${width}x${height}`);
