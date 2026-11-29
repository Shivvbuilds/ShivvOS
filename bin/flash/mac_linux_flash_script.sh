#!/bin/bash

clear
cd "$(dirname "$0")" || exit 1
echo
echo "1. Keep data and flash"
echo
echo "2. Wipe data and flash"
echo
read -r -p "Please select (default 1, press Enter to execute): " input

pdapt=$(command -v apt | grep "apt")
if [ -n "$pdapt" ]; then
    echo -n "]0;mac_linux_flash_script"
fi

pdfastboot=$(command -v fastboot | grep "fastboot")
if [ -z "$pdfastboot" ]; then
    if [ -z "$pdapt" ]; then
        sudo brew install android-platform-tools
    else
        sudo apt install fastboot -y
    fi
else
    echo "fastboot already installed"
fi

fastboot_path=$(which fastboot)
if [ -n "$fastboot_path" ]; then
    export ANDROID_PRODUCT_OUT=$(dirname "$fastboot_path")
fi

pdzstd=$(command -v zstd | grep "zstd")
if [ -z "$pdzstd" ]; then
    if [ -z "$pdapt" ]; then
        sudo brew install zstd
    else
        sudo apt install zstd -y
    fi
else
    echo "zstd already installed"
fi

if [ -f "super.zst" ]; then
    echo "Extracting super.zst, please wait..."
    zstd --rm -d super.zst -o super.img
    if [ $? -ne 0 ]; then
        echo "Decompression failed, exiting."
        exit 1
    fi
fi

if [ ! -f "super.img" ]; then
    echo "Required super.img is missing."
    exit 1
fi

echo "Validating device... Please boot into bootloader and verify device code is device_code"

if ! device_info="$(fastboot "$@" getvar product 2>&1)"; then
    device_info=""
fi
device_product="$(printf '%s
' "$device_info" | sed -n 's/^product:[[:space:]]*//p' | head -n 1)"
if [ "$device_product" != "device_code" ]; then
    echo "Mismatched image and device: expected device_code, got ${device_product:-unknown}"
    exit 1
fi

if [ -f "boot_tv.img" ]; then
    if [ ! -f "firmware-update/dtbo_tv.img" ]; then
        echo "Required custom dtbo image is missing."
        exit 1
    fi
else
    if [ ! -f "boot_official.img" ] || [ ! -f "firmware-update/dtbo.img" ]; then
        echo "Required official boot or dtbo image is missing."
        exit 1
    fi
fi

set -e

fastboot reboot bootloader
fastboot erase super
sleep 5

if [ -f "boot_tv.img" ]; then
    echo "Flashing custom kernel (boot_tv.img)..."
    fastboot flash boot_a boot_tv.img
    fastboot flash boot_b boot_tv.img
    fastboot flash dtbo_a firmware-update/dtbo_tv.img
    fastboot flash dtbo_b firmware-update/dtbo_tv.img
else
    echo "Flashing official kernel (boot_official.img)..."
    fastboot flash boot_a boot_official.img
    fastboot flash boot_b boot_official.img
    fastboot flash dtbo_a firmware-update/dtbo.img
    fastboot flash dtbo_b firmware-update/dtbo.img
fi
fastboot flash super super.img

if [ -z "$input" ] || [ "$input" -eq "1" ]; then
    echo
elif [ "$input" -eq "2" ]; then
    echo "Wiping userdata and metadata, please wait..."
    fastboot erase userdata
    fastboot erase metadata
fi

# SET_ACTION_SLOT_A_BEGIN
echo "Setting active slot to 'a'. This may take a moment; do not unplug or reboot manually."
fastboot set_active a
# SET_ACTION_SLOT_A_END

fastboot reboot
echo "Flash completed. If the phone does not reboot automatically, reboot manually."
exit 0
