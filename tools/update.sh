#!/usr/bin/env bash
# 최신 릴리스로 docs/index.html 을 다시 만들고, 바뀌었으면 커밋·push 한다.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "$(date '+%F %T') 시작"
.venv/bin/python src/build.py
if git diff --quiet -- docs/index.html; then echo "변경 없음"; exit 0; fi
git commit -q -m "docs: 최신 릴리스 반영" -- docs/index.html
git push -q origin main
echo "배포함"
