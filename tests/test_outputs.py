import json
from pathlib import Path


REPORT = Path("/app/report.json")


def load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_success_criterion_1_report_exists_and_is_valid_json():
    """Verifies success criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT.exists(), "missing /app/report.json"
    data = load_report()
    assert isinstance(data, dict), "report must be a JSON object"


def test_success_criterion_2_total_requests():
    """Verifies success criterion 2: total_requests is the total number of log entries."""
    data = load_report()
    assert data.get("total_requests") == 6


def test_success_criterion_3_unique_ips():
    """Verifies success criterion 3: unique_ips is the number of distinct client IP addresses."""
    data = load_report()
    assert data.get("unique_ips") == 3


def test_success_criterion_4_top_path():
    """Verifies success criterion 4: top_path is the request path that appears most often."""
    data = load_report()
    assert data.get("top_path") == "/index.html"