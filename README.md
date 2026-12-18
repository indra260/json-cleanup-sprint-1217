# First-Wins Map JSON Cleanup — one pass, numeric id sort, every field kept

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

The program makes one pass over the records, indexing the first
record seen for each id in a `Map` — later duplicates, whatever
different data they carry, are dropped untouched, and surviving
records are never rebuilt, so all their fields pass through exactly
as parsed. Numeric `Map` keys and a numeric sort comparator keep
negative and large safe-integer ids exact and in numeric rather
than string order (-10 before -2 before 1, 9007199254740991 last);
an empty input array returns an empty array. Stdout carries only
the resulting JSON array — no logging, no extra whitespace.

`main.py` writes that program to `/output/entry.txt`.
