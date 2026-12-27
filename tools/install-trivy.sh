#!/bin/bash
# 安裝指定版本的 Trivy，並核對檔案內容，避免裝到不同的東西。
set -euo pipefail
V=0.77.0
SUM=c9504e6ff8184b91e8e7266c84ad8538f76347f1e5488e07cb083855883cd9a6
T=$(mktemp -d)
curl -fsSL -o "$T/trivy.tar.gz" "https://github.com/aquasecurity/trivy/releases/download/v$V/trivy_${V}_Linux-64bit.tar.gz"
echo "$SUM  $T/trivy.tar.gz" | sha256sum -c -
tar -xzf "$T/trivy.tar.gz" -C "$T" trivy
sudo install "$T/trivy" /usr/local/bin/trivy
rm -rf "$T"
trivy --version | head -1
