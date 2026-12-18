import os

PROGRAM = """// JSON cleanup: keep the first record per id, sort by numeric id.
// Later duplicates are dropped; every field of a survivor is kept
// exactly as parsed, and stdout carries only the resulting array.
import { readFileSync } from "node:fs";

const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: index the first record seen for each id. Numeric Map
// keys keep negatives and large safe integers exact.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric order, not string order (-10 < -2 < 1 < 9007199254740991);
// an empty input stays an empty array.
const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);

process.stdout.write(JSON.stringify(cleaned));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PROGRAM)
