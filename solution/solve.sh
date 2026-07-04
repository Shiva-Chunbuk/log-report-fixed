#!/usr/bin/env bash
set -euo pipefail

python3 - <<'PY'
import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
total_requests = 0
ips = set()
paths = Counter()
request_re = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')

for raw_line in log_path.read_text().splitlines():
    line = raw_line.strip()
    if not line:
        continue
    total_requests += 1
    ips.add(line.split()[0])
    match = request_re.search(line)
    if match:
        paths[match.group(1)] += 1

top_path = min(
    (path for path, count in paths.items() if count == max(paths.values())),
    default="",
)

report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "top_path": top_path,
}

Path("/app/report.json").write_text(json.dumps(report, indent=2) + "\n")
PY
