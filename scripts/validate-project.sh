#!/usr/bin/env bash
set -euo pipefail

required_files=(
  "README.md"
  "CONTRIBUTING.md"
  "docs/ARCHITECTURE.md"
  "docs/BUILD_GUIDE.md"
  "docs/DEVICE_COMPATIBILITY.md"
  "docs/ROADMAP.md"
)

for file in "${required_files[@]}"; do
  if [[ ! -s "$file" ]]; then
    echo "::error::Missing or empty required file: $file"
    exit 1
  fi
  echo "OK: $file"
done

if grep -RInE 'BEGIN (RSA|OPENSSH|EC) PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}' \
  --exclude-dir=.git --exclude='validate-project.sh' .; then
  echo "::error::Possible secret material detected. Review matches before proceeding."
  exit 1
fi

echo "Project structure validation passed."
echo "Note: this check does not compile Android or produce a ROM."
