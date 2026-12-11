#!/bin/bash
# step1: clean + import -> out/templates/<slug>/cover-m.svg
slug=$1; H=$(python3 -c "import json;print(json.load(open('COVER.json'))['$slug'])")
mkdir -p work/$slug
src=${2:-src/$slug.svg}
python3 /home/claude/samawa/tools/clean_text_decor.py $(pwd)/$src $(pwd)/work/$slug/clean.svg $H 2>&1 | grep -v agent-proxy | grep -v "^-\|^If you\|^Allowed\|^Use the"
php imp.php work/$slug/clean.svg $slug $H > work/$slug/detected.json
