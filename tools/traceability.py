"""Builds a requirements-to-test traceability matrix.

Inputs:
  requirements/requirements.csv      the requirement IDs and descriptions
  features/**/*.feature              scenarios tagged with @REQ-... IDs
  reports/report.json               results of the last pytest run (optional)

Output: a Markdown table on stdout (and in the GitHub Actions job summary in CI).
With --strict, exits with code 1 if any requirement has no scenario, so CI can block on coverage gaps.

Usage:
  python tools/traceability.py            # report only
  python tools/traceability.py --strict   # fail on uncovered requirements
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS_FILE = ROOT / "requirements" / "requirements.csv"
FEATURES_DIR = ROOT / "features"
REPORT_FILE = ROOT / "reports" / "report.json"
REQ_TAG = re.compile(r"@(REQ-[A-Z0-9-]+)")


def load_requirements() -> dict[str, str]:
    with REQUIREMENTS_FILE.open(newline="") as f:
        return {row["id"]: row["description"] for row in csv.DictReader(f)}


def map_requirements_to_scenarios() -> dict[str, list[str]]:
    """Reads each feature file and links @REQ tags to the scenario right below them."""
    links: dict[str, list[str]] = {}
    for feature in sorted(FEATURES_DIR.rglob("*.feature")):
        pending_tags: list[str] = []
        for line in feature.read_text().splitlines():
            stripped = line.strip()
            if stripped.startswith("@"):
                pending_tags += REQ_TAG.findall(stripped)
            elif stripped.startswith(("Scenario:", "Scenario Outline:")):
                scenario = stripped.split(":", 1)[1].strip()
                for req_id in pending_tags:
                    links.setdefault(req_id, []).append(scenario)
                pending_tags = []
    return links


def load_results() -> dict[str, str]:
    """Scenario name -> passed / failed, from the Cucumber JSON report if it exists."""
    if not REPORT_FILE.exists():
        return {}
    results: dict[str, str] = {}
    for feature in json.loads(REPORT_FILE.read_text()):
        for scenario in feature.get("elements", []):
            statuses = [step["result"]["status"] for step in scenario.get("steps", [])]
            passed = bool(statuses) and all(status == "passed" for status in statuses)
            results[scenario["name"]] = "passed" if passed else "failed"
    return results


def build_matrix() -> tuple[str, list[str]]:
    requirements = load_requirements()
    links = map_requirements_to_scenarios()
    results = load_results()

    rows = ["| Requirement | Description | Scenario | Result |", "|---|---|---|---|"]
    uncovered = []
    for req_id, description in requirements.items():
        scenarios = links.get(req_id, [])
        if not scenarios:
            uncovered.append(req_id)
            rows.append(f"| {req_id} | {description} | **no test** | — |")
        for scenario in scenarios:
            rows.append(f"| {req_id} | {description} | {scenario} | {results.get(scenario, 'not run')} |")

    unknown = sorted(set(links) - set(requirements))
    if unknown:
        rows.append(f"\nTags with no matching requirement: {', '.join(unknown)}")
    return "\n".join(rows), uncovered


def main() -> int:
    matrix, uncovered = build_matrix()
    print("## Requirements traceability\n")
    print(matrix)
    if uncovered:
        print(f"\nRequirements without a test: {', '.join(uncovered)}")
        if "--strict" in sys.argv:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
