
"""
Project: OWASP Juice Shop - Software Quality Assurance
Author: Ifti Ahmed
Module: JMeter Performance Results Analysis

Purpose:
    Analyze raw Apache JMeter JTL execution results and generate
    a consolidated CSV performance report for three load scenarios.

Metrics:
    - Total, successful and failed requests
    - Average, minimum and maximum response times
    - 95th percentile response time
    - Throughput
    - Error rate
    - Test execution status

Acceptance Criteria:
    - Actual request count matches the expected request count.
    - All requests complete successfully.
    - Error rate is 0%.

    Response times and throughput are recorded for comparative
    analysis without imposing an artificial performance SLA.

Usage:
    python3 scripts/analyze_jmeter_results.py
"""

import csv
import math
import statistics
from pathlib import Path


# Locate the repository and JMeter results directory.
# Using an absolute path allows execution from any directory.
ROOT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT_DIR / "test-results" / "jmeter"


# Define the documented load testing scenarios.
# Format: Test ID, scenario, users, ramp-up, iterations.
SCENARIOS = [
    ("LT-01", "Baseline Load", 1, 1, 10),
    ("LT-02", "Moderate Load", 20, 5, 10),
    ("LT-03", "Higher Load", 50, 10, 10),
]


def analyze_scenario(test_id, name, users, rampup, loops):
    """
    Read a scenario's raw JTL results, calculate performance
    metrics and evaluate the defined acceptance criteria.
    """

    file_path = (
        RESULTS_DIR / f"{test_id.replace('-', '_')}_results.jtl"
    )

    # Ensure that the required execution results exist.
    if not file_path.is_file():
        raise FileNotFoundError(
            f"Missing JMeter results: {file_path}"
        )

    # Read individual HTTP request measurements.
    with file_path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError(f"No request data found in {file_path}")

    # Extract and sort response times in milliseconds.
    times = sorted(int(row["elapsed"]) for row in rows)

    total = len(rows)
    expected = users * loops

    # Count failed requests, including assertion failures.
    errors = sum(
        row["success"].lower() != "true"
        for row in rows
    )

    # Calculate P95 using the nearest-rank percentile method.
    p95 = times[math.ceil(0.95 * total) - 1]

    # Determine the request execution time window.
    # JMeter's default timestamps represent sample start times.
    start = min(int(row["timeStamp"]) for row in rows)

    end = max(
        int(row["timeStamp"]) + int(row["elapsed"])
        for row in rows
    )

    # Convert milliseconds into seconds and calculate throughput.
    duration = (end - start) / 1000
    throughput = total / duration if duration > 0 else 0

    # Evaluate the documented acceptance criteria.
    status = (
        "PASS"
        if total == expected and errors == 0
        else "FAIL"
    )

    # Return structured performance results.
    return {
        "Test ID": test_id,
        "Scenario": name,
        "Virtual Users": users,
        "Ramp-up (s)": rampup,
        "Iterations per User": loops,
        "Expected Requests": expected,
        "Actual Requests": total,
        "Successful Requests": total - errors,
        "Failed Requests": errors,
        "Average (ms)": round(statistics.mean(times), 2),
        "Minimum (ms)": min(times),
        "Maximum (ms)": max(times),
        "95th Percentile (ms)": p95,
        "Throughput (req/s)": round(throughput, 2),
        "Error Rate (%)": round(errors / total * 100, 2),
        "Status": status,
    }


def export_report(summary):
    """
    Export consolidated performance measurements to a CSV file
    for documentation, comparison and future analysis.
    """

    output = RESULTS_DIR / "Load_Testing_Results_Summary.csv"

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=summary[0].keys()
        )
        writer.writeheader()
        writer.writerows(summary)

    return output


def display_report(summary, output):
    """
    Display consolidated performance metrics and overall
    test execution status in the terminal.
    """

    print("\nJMETER LOAD TESTING - CONSOLIDATED RESULTS")
    print("=" * 100)

    for result in summary:
        print(
            f"{result['Test ID']} | "
            f"Users: {result['Virtual Users']} | "
            f"Requests: {result['Actual Requests']} | "
            f"Avg: {result['Average (ms)']} ms | "
            f"Min: {result['Minimum (ms)']} ms | "
            f"Max: {result['Maximum (ms)']} ms | "
            f"P95: {result['95th Percentile (ms)']} ms | "
            f"Throughput: {result['Throughput (req/s)']} req/s | "
            f"Errors: {result['Error Rate (%)']}% | "
            f"{result['Status']}"
        )

    print("=" * 100)

    print(
        f"Total requests: "
        f"{sum(r['Actual Requests'] for r in summary)}"
    )

    print(
        f"Total failures: "
        f"{sum(r['Failed Requests'] for r in summary)}"
    )

    print(
        f"Scenarios passed: "
        f"{sum(r['Status'] == 'PASS' for r in summary)}"
        f"/{len(summary)}"
    )

    print(f"CSV report saved: {output}")


def main():
    """
    Execute the complete performance analysis workflow:
    analyze scenarios, export CSV and display results.
    """

    summary = [
        analyze_scenario(*scenario)
        for scenario in SCENARIOS
    ]

    output = export_report(summary)
    display_report(summary, output)

    # Return a non-zero exit code if any scenario fails.
    return 0 if all(
        r["Status"] == "PASS" for r in summary
    ) else 1


# Execute the analysis when the script is run directly.
if __name__ == "__main__":
    raise SystemExit(main())