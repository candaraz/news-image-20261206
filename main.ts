// THE SUNDAY WORLD — news-image-20261206 entry (Node 22, stdlib only).
// The front page is drawn at build time by render.py (Pillow) and committed
// as entry.png; this program copies it to the grader's output directory.
// It reads nothing else, writes exactly one file, and is deterministic:
// the same entry.png bytes are copied on every run. The output directory
// itself is never removed, only written into.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url),
  join(outDir, "entry.png"));
