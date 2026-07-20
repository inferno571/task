import json
from pathlib import Path


REPORT = Path("/app/report.json")


def load_report():
    try:
        return json.loads(REPORT.read_text())
    except FileNotFoundError as err:
        raise AssertionError("no report.json found") from err
    except json.JSONDecodeError as err:
        raise AssertionError("report.json is not valid JSON") from err


def test_report_schema():
    """Criterion 1: report fields."""
    data = load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: request count."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique IP count."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top path."""
    assert load_report()["top_path"] == "/index.html"
