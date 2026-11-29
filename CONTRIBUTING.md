# Contributing

Thanks for helping improve this SM8250 ColorOS / OxygenOS porting toolkit. Please check your branch (`COS16/OOS16`), device codename, and ROM builds before opening an issue or pull request.

## Report a Problem

Use the [bug report form](https://github.com/Shivvbuilds/ShivvOS/issues/new?template=bug_report.yml) and include:

- SM8250 device model and codename (e.g., Realme GT Neo 3T / `RE54E4L1`, OnePlus 8T / `KB2000`)
- Branch, base ROM build, and port ROM build
- Host operating system and architecture
- Exact command and step where the failure occurs
- Sanitized logs and expected vs. actual behavior

Do not attach full ROM packages, proprietary images, private keys, device serial numbers, access tokens, or personal data.

## Open a Pull Request

- Target the matching branch (`COS16/OOS16` for Android 16/17 SM8250 work).
- Keep changes focused and well-scoped.
- List the exact syntax/device checks you ran (`bash -n`, `secilc`, device boot verification) and note anything left untested.
- Do not commit large binary archives (>50 MB where avoidable, >100 MB blocked by GitHub), credentials, signing keys, or `build/` outputs.
