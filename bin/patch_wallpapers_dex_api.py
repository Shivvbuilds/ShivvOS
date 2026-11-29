#!/usr/bin/env python3
import os, sys, re

base_dir = sys.argv[1] if len(sys.argv) > 1 else 'tmp/Wallpapers'
print(f"[*] Patching DEX API level to 36 in: {base_dir}")

# 1. Patch DeviceInfoUtilsKt.smali -> method i() returns 0x24 (36)
for dev_info_path in [
    os.path.join(base_dir, 'smali', 'classes6', 'com', 'oplus', 'wallpapers', 'rely', 'utils', 'DeviceInfoUtilsKt.smali'),
    os.path.join(base_dir, 'smali_classes6', 'com', 'oplus', 'wallpapers', 'rely', 'utils', 'DeviceInfoUtilsKt.smali')
]:
    if os.path.exists(dev_info_path):
        with open(dev_info_path, 'r', encoding='utf-8') as f:
            c = f.read()
        pattern_i = r'\.method public static final i\(\)I[\s\S]*?\.end method'
        repl_i = '''.method public static final i()I
    .locals 1

    const/16 v0, 0x24

    return v0
.end method'''
        if re.search(pattern_i, c):
            c = re.sub(pattern_i, repl_i, c)
            with open(dev_info_path, 'w', encoding='utf-8') as f:
                f.write(c)
            print("Patched DeviceInfoUtilsKt.smali -> i() returns 0x24 (36)")
        break

# 2. Patch i0.smali -> method c() returns 0x24 (36)
for i0_path in [
    os.path.join(base_dir, 'smali', 'classes6', 'com', 'oplus', 'wallpapers', 'rely', 'utils', 'i0.smali'),
    os.path.join(base_dir, 'smali_classes6', 'com', 'oplus', 'wallpapers', 'rely', 'utils', 'i0.smali')
]:
    if os.path.exists(i0_path):
        with open(i0_path, 'r', encoding='utf-8') as f:
            c = f.read()
        pattern_c = r'\.method private static c\(\)I[\s\S]*?\.end method'
        repl_c = '''.method private static c()I
    .locals 1

    const/16 v0, 0x24

    return v0
.end method'''
        if re.search(pattern_c, c):
            c = re.sub(pattern_c, repl_c, c)
            with open(i0_path, 'w', encoding='utf-8') as f:
                f.write(c)
            print("Patched i0.smali -> c() returns 0x24 (36)")
        break

# 3. Patch y0.smali -> first_api_level returns 0x24 (36)
for y0_path in [
    os.path.join(base_dir, 'smali', 'classes6', 'com', 'oplus', 'wallpapers', 'core', 'data', 'utils', 'y0.smali'),
    os.path.join(base_dir, 'smali_classes6', 'com', 'oplus', 'wallpapers', 'core', 'data', 'utils', 'y0.smali')
]:
    if os.path.exists(y0_path):
        with open(y0_path, 'r', encoding='utf-8') as f:
            c = f.read()
        target_y0 = 'invoke-static {v2, v3}, Lcom/oplus/wrapper/os/SystemProperties;->getInt(Ljava/lang/String;I)I\n\n    move-result v2'
        repl_y0 = 'invoke-static {v2, v3}, Lcom/oplus/wrapper/os/SystemProperties;->getInt(Ljava/lang/String;I)I\n\n    const/16 v2, 0x24'
        if target_y0 in c:
            c = c.replace(target_y0, repl_y0, 1)
            with open(y0_path, 'w', encoding='utf-8') as f:
                f.write(c)
            print("Patched y0.smali -> v2 is 0x24 (36)")
        break

# 4. Patch AbsWallpapersApp.smali -> ro.product.first_api_level parseInt returns 0x24 (36)
for abs_path in [
    os.path.join(base_dir, 'smali', 'classes6', 'com', 'oplus', 'wallpapers', 'rely', 'AbsWallpapersApp.smali'),
    os.path.join(base_dir, 'smali_classes6', 'com', 'oplus', 'wallpapers', 'rely', 'AbsWallpapersApp.smali')
]:
    if os.path.exists(abs_path):
        with open(abs_path, 'r', encoding='utf-8') as f:
            c = f.read()
        target_abs = 'invoke-static {p0}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I\n\n    move-result p0'
        repl_abs = 'invoke-static {p0}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I\n\n    const/16 p0, 0x24'
        if target_abs in c:
            c = c.replace(target_abs, repl_abs, 1)
            with open(abs_path, 'w', encoding='utf-8') as f:
                f.write(c)
            print("Patched AbsWallpapersApp.smali -> p0 is 0x24 (36)")
        break

print("Done patching DEX API level to 36!")
