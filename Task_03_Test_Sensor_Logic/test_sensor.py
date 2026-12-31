
import csv
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).parent
INPUT_DIR = BASE_DIR / "Input"
OUTPUT_DIR = BASE_DIR / "Output"

# Read original sensor data
input_file = INPUT_DIR / "practice-data.csv"

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Test 1: Normal input
sample = data[0]

normal_pass = (
    sample["sample_id"] != ""
    and sample["sensor"] != ""
    and sample["value"] != ""
    and sample["threshold"] != ""
    and float(sample["value"]) <= float(sample["threshold"])
)

# Test 2: Missing or empty input
# Synthetic example with missing sensor value
missing_sample = {
    "sample_id": "SYNTHETIC-001",
    "timestamp": "2026-01-03T08:00:00Z",
    "sensor": "",
    "value": "25",
    "threshold": "50",
    "status": "open"
}

missing_pass = all(
    missing_sample[field].strip() != ""
    for field in [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]
)

# Test 3: Constraint violation
sample = data[2]

constraint_pass = (
    float(sample["value"]) <= float(sample["threshold"])
)

# Prepare test results
results = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "Valid input - PASS",
        "observed": "Valid input - PASS" if normal_pass
                    else "Invalid input - FAIL",
        "pass_fail": "PASS" if normal_pass else "FAIL",
        "evidence": "SAMPLE-0001: value 42 <= threshold 60"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Missing sensor detected",
        "observed": "Missing sensor detected" if not missing_pass
                    else "No missing field detected",
        "pass_fail": "PASS" if not missing_pass else "FAIL",
        "evidence": "SYNTHETIC-001: sensor field is empty"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Out-of-range value detected",
        "observed": "Out-of-range value detected"
                    if not constraint_pass
                    else "Value within threshold",
        "pass_fail": "PASS" if not constraint_pass else "FAIL",
        "evidence": "SAMPLE-0003: value 71 > threshold 56"
    }
]

# Create Output folder if needed
OUTPUT_DIR.mkdir(exist_ok=True)

# Save test results
output_file = OUTPUT_DIR / "test-results.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

# Display results
print("SENSOR LOGIC TESTING")
print("--------------------")

for result in results:
    print(result["test_id"], "-", result["test_case"],
          "-", result["pass_fail"])

print("\nTest results saved successfully!")
print("Output file:", output_file)


# Additional validation of all original records

print("\nFULL DATA VALIDATION")
print("--------------------")

missing_count = 0
out_of_range_count = 0

for row in data:
    required_fields = [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]

    if any(not row[field].strip() for field in required_fields):
        missing_count += 1
        print(row["sample_id"], "- Missing data")
        continue

    if float(row["value"]) > float(row["threshold"]):
        out_of_range_count += 1
        print(row["sample_id"], "- Out of range")

print("\nTotal records:", len(data))
print("Missing records:", missing_count)
print("Out-of-range records:", out_of_range_count)
