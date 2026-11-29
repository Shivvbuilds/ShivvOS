<div align="center">

# ShivvOS — SM8250 ColorOS / OxygenOS Porting Toolkit

Automated Linux & WSL2 build toolkit for porting **ColorOS / OxygenOS (Android 14–17)** onto **Qualcomm Snapdragon 865 / 870 (`SM8250` / `SM8250-AC`)** devices.

</div>

## Overview

Forked from [toraidl/coloros_port](https://github.com/toraidl/coloros_port) and customized into a single unified CLI (`port.sh` + `functions.sh`) with **SM8250 / SM8250-AC** hardware compatibility fixes, SELinux split-policy precompilation (`secilc`), Camera 5.0 / Audio / IMS HIDL support, and kernel 4.19 runtime workarounds for Android 16/17 ports.

> **Scope:** Target compatibility depends on the exact device, base ROM, and port ROM pairing. Check your device codename, partition layout, and base build before flashing.

## Supported SM8250 Devices

Only Snapdragon 865 (`SM8250`) and Snapdragon 870 (`SM8250-AC`) devices are listed as targets for this repository:

| Brand | Device Name | Model / Codename IDs | SoC | Repo Status |
|---|---|---|---|---|
| **Realme** | **Realme GT Neo 3T** | `RE54E4L1` / `RMX3371` / `RMX3372` | Snapdragon 870 (`SM8250-AC`) | **Verified (`COS16/OOS16`, Android 17 port)** — Camera 5.0 master filters & sensor configs, AudioEffectCenter, HIDL IMS, SELinux precompiled policy, 4.19 kernel fixes |
| **Realme** | **Realme GT Neo 2** | `RE5473` / `RE879AL1` / `RMX3370` | Snapdragon 870 (`SM8250-AC`) | `super` partition sizing & device compatibility supported |
| **OnePlus** | **OnePlus 8** | `OnePlus8` / `IN2010`, `IN2011`, `IN2012`, `IN2013` | Snapdragon 865 (`SM8250`) | Device overlays, `super` sizing & model rules present |
| **OnePlus** | **OnePlus 8 Pro** | `OnePlus8Pro` / `IN2020`, `IN2021`, `IN2022`, `IN2023` | Snapdragon 865 (`SM8250`) | Device overlays, `super` sizing & model rules present |
| **OnePlus** | **OnePlus 8T** | `OnePlus8T` / `KB2000`, `KB2001`, `KB2003`, `KB2005` | Snapdragon 865 (`SM8250`) | Device overlays, `super` sizing & A/B / non-A/B handling present |
| **OnePlus** | **OnePlus 9R** | `OnePlus9R` / `LE2101` | Snapdragon 870 (`SM8250-AC`) | Device OTA/releasetools (`devices/OnePlus9R/`) & `super` sizing present |
| **OPPO** | **OPPO Find X3** | `OP4E5D` | Snapdragon 870 (`SM8250-AC`) | Device OTA/releasetools (`devices/OP4E5D/`), display panel SELinux fix & `super` sizing present |

## Key SM8250 / Android 17 Features

- **Unified CLI in `port.sh`:** Full ROM porting, targeted partition repacking (`--repack`), flashable zip creation (`--flashable-zip`), and incremental zip updating (`--update-zip`) without external helper scripts.
- **SELinux & Policy Sync:** Enforcing-ready runtime SELinux fixes (`system_ext` + `vendor`), `toolbox_exec` labeling for `resetprop` / `xeu_toolbox`, and automatic `odm/etc/selinux/precompiled_sepolicy*` + `.sha256` recompilation via `secilc`.
- **Android 11 Vendor + Android 17 System Bridge:** FCM 5 / VNDK 30 / legacy HAL VINTF compatibility, `ueventd.rc` bridge, HIDL IMS fallback, `qspm` seccomp `renameat2`, and legacy 4.19 kernel fixes (`traced` vsock crash-loop prevention & dead `userdebug` init exec cleanup).
- **SM8250 Camera, Audio & Smoothness:** GT Neo 3T Camera 5.0 master filters & sensor calibration overlays, 3-cluster `power_profile.xml`, `AudioEffectCenter` / Dolby handling, UI Gaussian blur & touch resampling props.

## Setup & Usage

Run on Ubuntu, Debian/Kali, or WSL2 (`x86_64`):

```shell
sudo apt update
sudo apt install -y git
git clone -b COS16/OOS16 https://github.com/Shivvbuilds/ShivvOS.git
cd ShivvOS
sudo ./setup.sh
```

### Build a Port ROM

```shell
# Full port (extracts base + port ROM, patches, and packs)
sudo ./port.sh /path/to/base-rom /path/to/port-rom

# Build and stop right after repacking partition images
sudo ./port.sh --pack-only /path/to/base-rom /path/to/port-rom

# Repack specific unpacked partitions under build/portrom/images/
sudo ./port.sh --repack system system_ext vendor odm

# Build or update a flashable zip
sudo ./port.sh --flashable-zip --base-zip /path/to/base.zip --out-zip out/rom.zip
sudo ./port.sh --update-zip out/rom.zip system system_ext vendor odm
```

> **Note on >100 MB optional archives:** `devices/common/32bit-compatibility.zip` and `devices/common/realme_gesture.zip` exceed GitHub's 100 MB file limit and are excluded in `.gitignore`. When absent on a fresh clone, `port.sh` prints a warning and continues cleanly in 64-bit vendor mode.

## Safety Warning

Use only ROM packages you are authorized to obtain and redistribute. Back up your data before flashing and verify the target device codename, slot layout (`_a` / `_b`), and super partition size. Do not attach full ROM packages, private keys, tokens, or device serial numbers to issues.

## Contributing & Maintenance

- [Contribution Guide](CONTRIBUTING.md)
- [Maintenance Plan](docs/MAINTENANCE_PLAN.md)

## Credits

Built on top of upstream [toraidl/coloros_port](https://github.com/toraidl/coloros_port) and open-source Android tooling:

- [BypassSignCheck](https://github.com/Weverses/BypassSignCheck) by Weverses
- [contextpatch](https://github.com/ColdWindScholar/TIK) by ColdWindScholar
- [fspatch](https://github.com/affggh/fspatch) by affggh
- [gettype](https://github.com/affggh/gettype) by affggh
- [lpunpack](https://github.com/unix3dgforce/lpunpack) by unix3dgforce
- [miui_port](https://github.com/ljc-fight/miui_port) by ljc-fight
