#!/bin/bash
# Porting environment requirements

if [ "$(id -u)" != "0" ] && [ "$(uname -m)" == "x86_64" ] && [ "$(uname)" == "Linux" ]; then
    echo "Please run as root (sudo ./setup.sh)"
    exit 1
fi

if [ "$(uname -m)" == "x86_64" ] && [ "$(uname)" == "Linux" ]; then
    echo "Device arch: Linux x86_64"
    apt update -y
    apt upgrade -y
    apt install -y aria2 python3 busybox zip unzip p7zip-full openjdk-21-jre zstd bc android-sdk-libsparse-utils xmlstarlet
    if [ $? -ne 0 ]; then
        echo "Installation may have failed. Run manually: apt install -y aria2 python3 busybox zip unzip p7zip-full openjdk-21-jre zstd bc android-sdk-libsparse-utils xmlstarlet"
    fi
fi

if [ "$(uname -m)" == "aarch64" ]; then
    echo "Device arch: aarch64"
    apt update -y
    apt upgrade -y
    apt install -y python busybox zip unzip p7zip openjdk-21 zipalign zstd xmlstarlet
fi

if [ "$(uname)" == "Darwin" ] && [ "$(uname -m)" == "x86_64" ]; then
    echo "Device arch: macOS x86_64"
    pip3 install busybox
    brew install aria2 openjdk zstd coreutils gdu gnu-sed gnu-getopt grep xmlstarlet
fi
