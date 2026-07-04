import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')


def _expected_report():
    total_requests = 0
    ips = set()
    paths = Counter()

    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total_requests += 1
        ips.add(line.split()[0])
        match = REQUEST_RE.search(line)
        assert match, f"malformed request line in fixture: {line}"
        paths[match.group(1)] += 1

    top_count = max(paths.values())
    top_path = min(path for path, count in paths.items() if count == top_count)
    return {
        "total_requests": total_requests,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def _actual_report():
    return json.loads(REPORT_PATH.read_text())


def test_criterion_1_report_exists_and_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    assert isinstance(_actual_report(), dict), "report.json must contain a JSON object"


def test_criterion_2_report_has_exact_schema():
    """Success criterion 2: the JSON object contains exactly the required keys."""
    report = _actual_report()
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_criterion_3_total_requests_is_correct():
    """Success criterion 3: total_requests is correct for /app/access.log."""
    assert _actual_report()["total_requests"] == _expected_report()["total_requests"]


def test_criterion_4_unique_ips_is_correct():
    """Success criterion 4: unique_ips is correct for /app/access.log."""
    assert _actual_report()["unique_ips"] == _expected_report()["unique_ips"]


def test_criterion_5_top_path_is_correct():
    """Success criterion 5: top_path is correct, including the tie-break rule."""
    assert _actual_report()["top_path"] == _expected_report()["top_path"]
