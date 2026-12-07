# FLEET BATTERY — run 47182381640 (workflow full-seat-battery, head 311cba99)

created 2026-12-03T19:12:19Z · run conclusion failure · logs filed per seat

| seat | job | receipts (instrument / roundtrip / read-api) | result | checks |
|---|---|---|---|---|
| p0tat0-loom | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| avrea-linux-arm64 | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| seat-rig-rig | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| avrea-windows | failure | none — red before kit | Python 3.15.2 | n/a |
| github-windows | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| avrea-linux-x64 | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| avrea-macos | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |
| github-ubuntu-x64 | success | 9e45b168282a… / e28b990f80b5… / 97c837260991… | RESULT: ALL PASS | MATCH |

Common per-seat receipts expected and measured: instrument 9e45b168282a9b97… · roundtrip e28b990f80b57eae… · read-api 97c8372609912e78… · budget 8cb72ab6e99d64ac…
No DELTA_RECEIPT line exists in this workflow; it does not run the delta comparator. Each green seat also printed independent-reader AGREE True and the locked/lock-removed concurrency arms.

RED SEAT avrea-windows: failed step ['Python 3.15.2'] before any kit command. Error: [31mERROR(B[m: command failed: unzip -q /tmp/tmp.2iaSc8FPrX/input.zip -d /tmp/tmp.2iaSc8FPrX | ##[error]Process completed with exit code 1.
