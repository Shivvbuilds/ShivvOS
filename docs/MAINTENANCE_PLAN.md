# Maintenance Plan

This roadmap tracks ongoing maintenance and verification for the **SM8250** (`Snapdragon 865 / 870`) ColorOS / OxygenOS porting toolkit.

## Scope

- Focused exclusively on **SM8250 / SM8250-AC** hardware (`Realme GT Neo 3T`, `Realme GT Neo 2`, `OnePlus 8`, `OnePlus 8 Pro`, `OnePlus 8T`, `OnePlus 9R`, `OPPO Find X3`).
- `COS16/OOS16` branch targets Android 16/17 system + Android 11 vendor compatibility.

## Planned Checks & Improvements

- **Verified compatibility matrix:** Record tested device codename, base ROM build, port ROM build, kernel version, boot status, SELinux status, and hardware checks per release.
- **Deterministic CI checks:** Run shell syntax checks (`bash -n port.sh functions.sh`), Python bytecode checks (`py_compile`), and `--help` smoke checks without requiring proprietary ROM binaries.
- **SELinux policy hygiene:** Keep runtime AVC rules verified with `secilc` and avoid non-`neverallow`-compliant overrides.
- **Optional large-asset fallback:** Ensure builds degrade cleanly when >100 MB optional packs (`32bit-compatibility.zip`, `realme_gesture.zip`) are omitted on fresh clones.
