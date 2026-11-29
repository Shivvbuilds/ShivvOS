#!/usr/bin/env python3
"""
Patch ColorOS 16/17 Wallpapers.apk smali to unlock Sublime Grandeur, Mountain weather wallpapers,
Live Clock, Flux online themes, dynamic video wallpapers, and prevent black wallpaper on realme devices.
"""

from __future__ import annotations
import os
import re
import sys
from pathlib import Path

# Resolve root directory from CLI argument or default
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
else:
    root = Path("/home/Shivv/ShivvOS/coloros_port/tmp/Wallpapers")

print(f"[*] Patching Wallpapers features and anti-black screen in: {root}")

# 1. Force boolean feature flags in rely/utils
FORCE_TRUE_FILES = (
    "AppFeatureUtil$isWeatherWallpaperFeature$2.smali",
    "AppFeatureUtil$isVideoWallpaperFeature$2.smali",
    "AppFeatureUtil$isSupportOnlineTheme$2.smali",
    "AppFeatureUtil$isSupportOnlineWallpaper$2.smali",
    "AppFeatureUtil$supportClockPhotoFrameFeature$2.smali",
    "AppFeatureUtil$isBigClockFeature$2.smali",
    "AppFeatureUtil$isLivePhotoWallpaperFeature$2.smali",
)

FORCE_FALSE_FILES = (
    "AppFeatureUtil$isRemoveLiveWallpaper$2.smali",
    "AppFeatureUtil$isLightLowOS$2.smali",
    "AppFeatureUtil$isOs16ConfidentialInfinite$2.smali",
    "AppFeatureUtil$isOs16ConfidentialODC$2.smali",
    "AppFeatureUtil$isLiveWallpaperDisable$2.smali",
    "AppFeatureUtil$isWallpaperNewAnimDisable$2.smali",
)

def patch_invoke_boolean(file_path: Path, return_val: bool) -> bool:
    if not file_path.is_file():
        return False
    content = file_path.read_text(encoding="utf-8")
    val_str = "TRUE" if return_val else "FALSE"
    replacement = f""".method public final invoke()Ljava/lang/Boolean;
    .locals 1

    sget-object v0, Ljava/lang/Boolean;->{val_str}:Ljava/lang/Boolean;

    return-object v0
.end method"""
    pattern = r"\.method public final invoke\(\)Ljava/lang/Boolean;[\s\S]*?\.end method"
    new_content = re.sub(pattern, replacement, content)
    file_path.write_text(new_content, encoding="utf-8")
    print(f"[+] Patched {file_path.name} -> Boolean.{val_str}")
    return True

for p in root.rglob("com/oplus/wallpapers/rely/utils"):
    if p.is_dir():
        for fname in FORCE_TRUE_FILES:
            patch_invoke_boolean(p / fname, True)
        for fname in FORCE_FALSE_FILES:
            patch_invoke_boolean(p / fname, False)

# 2. AppFeatureUtil.smali: Static methods
for afu_file in root.rglob("AppFeatureUtil.smali"):
    content = afu_file.read_text(encoding="utf-8")

    # R must be TRUE (full feature weight / preview_eng_n)
    # w0 must be TRUE (isWeatherWallpaperFeature)
    methods_to_true = ("u0", "s0", "j0", "F", "t", "T", "q0", "A", "N", "R", "w0")
    for m in methods_to_true:
        pattern = rf"\.method public static final {m}\(\)Z[\s\S]*?\.end method"
        repl = f""".method public static final {m}()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method"""
        content = re.sub(pattern, repl, content)

    methods_to_false = ("Q", "c", "d", "U", "t0", "r", "v")
    for m in methods_to_false:
        pattern = rf"\.method public static final {m}\(\)Z[\s\S]*?\.end method"
        repl = f""".method public static final {m}()Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method"""
        content = re.sub(pattern, repl, content)

    afu_file.write_text(content, encoding="utf-8")
    print(f"[+] Patched {afu_file.name}: all feature gates and animation flags unlocked (including R and w0)")

# 3. DeviceInfoUtilsKt.smali: Brand bypass (S()->0, R()->1, b()->4, x()->'oneplus')
for dev_path in root.rglob("DeviceInfoUtilsKt.smali"):
    content = dev_path.read_text(encoding="utf-8")
    
    # S() -> return false (0) [not realme]
    content = re.sub(
        r'\.method public static final S\(\)Z[\s\S]*?\.end method',
        """.method public static final S()Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method""",
        content
    )
    
    # R() -> return true (1) [is oneplus flagship tier]
    content = re.sub(
        r'\.method public static final R\(\)Z[\s\S]*?\.end method',
        """.method public static final R()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method""",
        content
    )
    
    # b() -> return 4 (flagship anim level 4)
    content = re.sub(
        r'\.method public static final b\(\)I[\s\S]*?\.end method',
        """.method public static final b()I
    .locals 1

    const/4 v0, 0x4

    return v0
.end method""",
        content
    )
    
    # x() -> return "oneplus" (MUST USE return-object FOR OBJECT/STRING!)
    content = re.sub(
        r'\.method public static final x\(\)Ljava/lang/String;[\s\S]*?\.end method',
        """.method public static final x()Ljava/lang/String;
    .locals 1

    const-string v0, "oneplus"

    return-object v0
.end method""",
        content
    )
    
    dev_path.write_text(content, encoding="utf-8")
    print(f"[+] Patched {dev_path.name}: S()->0 (not realme), R()->1, b()->4, x()->'oneplus'")

# 4. ThemeInspirationViewModel.smali: isOplusVersion -> true
for vm_path in root.rglob("ThemeInspirationViewModel.smali"):
    content = vm_path.read_text(encoding="utf-8")
    content = re.sub(
        r'\.method public final isOplusVersion\(\)Z[\s\S]*?\.end method',
        """.method public final isOplusVersion()Z
    .locals 1

    const/4 v0, 0x1

    return v0
.end method""",
        content
    )
    vm_path.write_text(content, encoding="utf-8")
    print(f"[+] Patched {vm_path.name}: isOplusVersion() -> return 1")

# 5. Trap 1: AssetsUtil.smali: neutralize method f (prevents realme brand stripping playableMedia to NONE)
for assets_path in root.rglob("AssetsUtil.smali"):
    content = assets_path.read_text(encoding="utf-8")
    pattern_f = r'(\.method private final f\(Lcom/oplus/wallpapers/core/data/model/themes/InspirationThemeData;\)V)(.*?)(?=\.end method)'
    new_f = r'\1\n    .locals 0\n\n    return-void\n'
    new_content = re.sub(pattern_f, new_f, content, flags=re.DOTALL)
    if new_content != content:
        assets_path.write_text(new_content, encoding="utf-8")
        print(f"[+] Patched {assets_path.name}: neutralized method f (anti-stripping realme fix)")

# 6. Trap 2: ThemesRestoreHandler.smali: neutralize methods g and h (prevents resetting playableMedia and 3D URIs)
for restore_path in root.rglob("ThemesRestoreHandler.smali"):
    content = restore_path.read_text(encoding="utf-8")
    pattern_g = r'(\.method private final g\(Lcom/oplus/wallpapers/core/data/model/themes/InspirationThemeData;\)V)(.*?)(?=\.end method)'
    new_g = r'\1\n    .locals 0\n\n    return-void\n'
    content = re.sub(pattern_g, new_g, content, flags=re.DOTALL)

    pattern_h = r'(\.method private final h\(Lcom/oplus/wallpapers/core/data/model/themes/InspirationThemeData;\)V)(.*?)(?=\.end method)'
    new_h = r'\1\n    .locals 0\n\n    return-void\n'
    content = re.sub(pattern_h, new_h, content, flags=re.DOTALL)
    restore_path.write_text(content, encoding="utf-8")
    print(f"[+] Patched {restore_path.name}: neutralized methods g and h (anti-reset realme fix)")

# 7. ChooseWallpaperPanel.smali: shouldHideMountainTaoCategory -> return false (0)
# This prevents skipping/hiding Sublime Grandeur / Mountain weather wallpaper from the picker UI!
for choose_path in root.rglob("ChooseWallpaperPanel*.smali"):
    content = choose_path.read_text(encoding="utf-8")
    pattern_hide = r'\.method\s+(?:private|public|protected)?\s*(?:final\s+)?shouldHideMountainTaoCategory\([^\)]*\)Z[\s\S]*?\.end method'
    repl_hide = """.method private final shouldHideMountainTaoCategory(Ljava/lang/String;)Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method"""
    new_content = re.sub(pattern_hide, repl_hide, content)
    if new_content != content:
        choose_path.write_text(new_content, encoding="utf-8")
        print(f"[+] Patched {choose_path.name}: shouldHideMountainTaoCategory -> return 0 (always show Mountain Tao weather wallpaper)")

print("[*] Wallpapers full anti-black screen & feature patch complete!")
