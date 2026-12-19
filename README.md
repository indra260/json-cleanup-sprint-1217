# First Record Wins — one Set pass, overflow-safe numeric id sort, every field kept

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/indra260/json-cleanup-sprint-1217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/indra260/json-cleanup-sprint-1217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## About

Bounty: https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88

@naakent's entry for "JSON Cleanup Sprint: One Program, Perfect
Output" on make.fun. The judged text is a complete Node.js 22
program (standard library only) that reads a JSON array of objects
from stdin, keeps the first record for each id, sorts the survivors
by ascending numeric id, and writes the resulting JSON array to
stdout with every field preserved.

The program makes a single pass with a `Set` of ids already kept:
adding a duplicate id is a no-op, so the Set grows only for a first
record — one hash lookup per record, no value map to spread later.
Later duplicates, whatever different data they carry, are dropped
untouched, and surviving records are never rebuilt, so all their
fields pass through exactly as parsed. Ids are compared with `<`
and `>` instead of subtraction, which stays exact even when
opposite-signed safe integers would push `a.id - b.id` past 2^53;
the order is numeric, never string order (-10 before -2 before 0
before 1, 9007199254740991 last), 0 and -0 share one slot so the
first of them wins, a stray BOM is stripped, and an empty input
array returns an empty array. Stdout carries only the resulting
JSON array — no logging, no extra whitespace.

`main.py` writes that program to `/output/entry.txt`.
