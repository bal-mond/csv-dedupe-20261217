# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bal-mond/csv-dedupe-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bal-mond/csv-dedupe-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`main.py` writes the entry text to `/output/entry.txt`: a lean Node program (`main.mjs`) that deduplicates CSV data rows — header once unchanged, exact duplicate rows removed keeping first occurrence and original order, whole-line comparison, one trailing blank line ignored, CRLF treated as the same row, every output line newline-terminated.

Verified locally: entry is 885 characters (gate 1–1000). The embedded Node program was extracted and run with Node v24 on 11 cases — duplicates, trailing blank, no final newline, header-only (with and without newline), a data row equal to the header, empty file, CRLF input, duplicated blank rows mid-file, two trailing blanks, and order preservation — all passed.
