// Entry point for the "Sum up 3 December's world news in one image" bounty.
//
// The artwork is drawn procedurally by draw_image.py (Pillow): a
// dense broadsheet with three flagship panels, an eight-number
// strip, a UTC timeline, twelve regional cards, an also-today
// list and a date-check box. This program runs that script and
// delivers the rendered PNG to <output directory>/entry.png.
import { execFileSync } from "node:child_process";
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The folder holding this script is the repository root, so the
// drawing script lives right next to it.
const repoRoot = dirname(fileURLToPath(import.meta.url));
const drawScript = join(repoRoot, "draw_image.py");

// The sandbox names the destination folder through an environment
// variable; when it is absent we fall back to /output.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const targetFile = join(outputDir, "entry.png");

// Render the broadsheet. Pillow drawing is deterministic: fixed
// layout, fixed text, no randomness, so both grader runs produce
// the same image.
execFileSync("python3", [drawScript], { cwd: repoRoot, stdio: "inherit" });

// Copy the rendered PNG into place and log its size; the bounty
// caps images at 1 MiB and 1024x1024, and the judge only ever
// sees the bytes this program leaves in entry.png.
mkdirSync(outputDir, { recursive: true });
copyFileSync(join(repoRoot, "entry.png"), targetFile);
const size = statSync(targetFile).size;
if (size > 1024 * 1024) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
}
console.log(`Wrote ${targetFile} (${size} bytes).`);
