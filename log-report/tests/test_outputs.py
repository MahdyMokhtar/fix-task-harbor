import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Read and parse /app/report.json for the value checks below."""
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and contains a valid JSON object."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    assert isinstance(_load(), dict), "report.json must contain a JSON object"


def test_total_requests():
    """Success criterion 2: total_requests equals the number of request lines (6)."""
    assert _load().get("total_requests") == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert _load().get("unique_ips") == 3


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path (/index.html)."""
    assert _load().get("top_path") == "/index.html"
