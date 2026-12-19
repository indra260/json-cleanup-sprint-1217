import os

PROGRAM = """// JSON cleanup: the first record for each id wins, and the survivors
// are sorted by ascending numeric id. Later duplicates are dropped
// untouched and surviving records are never rebuilt, so every field
// passes through exactly as parsed. Stdout carries only the array.
import { readFileSync } from "node:fs";

// Inputs are always valid JSON; strip a stray BOM if one sneaks in.
const records = JSON.parse(readFileSync(0, "utf8").replace(/^\\uFEFF/, ""));

// One pass. Adding an id already in the Set is a no-op, so the Set
// grows only for a first record: one hash lookup per record decides
// keep-or-drop, and there is no value Map to spread afterwards.
// Numeric keys keep negatives and large safe integers exact, and 0
// and -0 share one slot, so whichever appears first survives.
const seen = new Set();
const cleaned = [];
for (const record of records) {
  const before = seen.size;
  seen.add(record.id);
  if (seen.size !== before) cleaned.push(record);
}

// Compare ids directly rather than subtracting them: a.id - b.id can
// overflow past 2^53 when opposite-signed safe integers meet, while
// < and > stay exact at every magnitude. The order is numeric, not
// string order (-10 < -2 < 0 < 1 < 9007199254740991), and an empty
// input array stays an empty array.
cleaned.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(cleaned));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PROGRAM)
