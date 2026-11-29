#! /bin/bash

set -euo pipefail

cd "$(dirname "$0")"

# Use the "stable" changelog to omit unreleased changes.
wget --quiet --output-document=src/CHANGELOG.md https://raw.githubusercontent.com/jendrikseipp/rednotebook/stable/CHANGELOG.md
python3 src/build.py src/CHANGELOG.md
