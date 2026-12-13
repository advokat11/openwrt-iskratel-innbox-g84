#!/bin/sh
# Build OpenWrt for Iskratel Innbox G84 from upstream sources plus this port.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
BASE=$(cat "$HERE/OPENWRT_BASE")
DIR=${1:-openwrt}

[ -d "$DIR/.git" ] || git clone https://git.openwrt.org/openwrt/openwrt.git "$DIR"
cd "$DIR"
git checkout -B innbox-g84 "$BASE"
git am "$HERE"/patches/*.patch
./scripts/feeds update -a
./scripts/feeds install -a
cp "$HERE/diffconfig" .config
rm -rf files && cp -r "$HERE/files" files
make defconfig
make -j"$(nproc)" download
make -j"$(nproc)"
ls -l bin/targets/econet/en7528/*iskratel_innbox-g84*
