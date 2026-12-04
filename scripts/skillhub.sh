#!/usr/bin/env bash
set -euo pipefail

kit_version=2026.8.5
kit_sha256=3bbe2ba15ada2eb7a94a2b760fead83be5f4164ab28a6c8b0944dbc539f7e236
kit_url="https://skillhub-1388575217.cos.ap-guangzhou.myqcloud.com/install/skillhub-cli-$kit_version.tar.gz"
kit_dir=$(mktemp -d)
trap 'rm -rf "$kit_dir"' EXIT

curl --fail --silent --show-error --location --retry 2 --max-time 30 "$kit_url" -o "$kit_dir/kit.tar.gz"
printf '%s  %s\n' "$kit_sha256" "$kit_dir/kit.tar.gz" | shasum -a 256 -c -
tar -xzf "$kit_dir/kit.tar.gz" -C "$kit_dir" cli/skills_store_cli.py cli/skills_upgrade.py cli/version.json cli/metadata.json
SKILLHUB_SKIP_SELF_UPGRADE=true python3 "$kit_dir/cli/skills_store_cli.py" "$@" --host https://api.skillhub.cn
