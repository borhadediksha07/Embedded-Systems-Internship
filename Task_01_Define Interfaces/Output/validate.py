
import csv
import math
from pathlib import Path
from datetime import datetime

INPUT_FILE = Path("Input/practice-data.csv")
OUTPUT_FILE = Path("Output/validated-data.csv")

VALID_SENSORS = ["temperature", "voltage", "current"]
VALID_STATUSES = ["open", "pending", "closed"]

REQUIRED_FIELDS = [
    "sample_id", "timestamp", "sensor",
    "value", "threshold", "status"
]


def validate_record(record):
    errors = []

    # Check missing fields
    for field in REQUIRED_FIELDS:
        if not str(record.get(field, "")).strip():
            errors.append("Missing " + field)

    if errors:
        return errors

    # Check sensor name
    if record["sensor"] not in VALID_SENSORS:
        errors.append("Invalid sensor name")

    # Check numeric values
    for field in ["value", "threshold"]:
        try:
            number = float(record[field])

            if not math.isfinite(number):
                errors.append(field + " must be finite")
            elif number < 0:
                errors.append(field + " cannot be negative")

        except ValueError:
            errors.append(field + " must be numeric")

    # Check timestamp
    try:
        datetime.fromisoformat(
            record["timestamp"].replace("Z", "+00:00")
        )
    except ValueError:
        errors.append("Invalid timestamp")

    # Check status
    if record["status"] not in VALID_STATUSES:
        errors.append("Invalid status")

    return errors


def main():

    print("SENSOR DATA VALIDATION")
    print("----------------------")

    # Read original CSV file
    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    print("Total records:", len(records))

    valid_count = 0
    invalid_count = 0
    validated_records = []

    # Validate each record
    for record in records:
        errors = validate_record(record)

        if errors:
            invalid_count += 1
            result = "INVALID"
        else:
            valid_count += 1
            result = "VALID"

        output_record = record.copy()
        output_record["validation_result"] = result
        output_record["validation_errors"] = "; ".join(errors)

        validated_records.append(output_record)

    # Save separate validated output CSV
    output_fields = REQUIRED_FIELDS + [
        "validation_result",
        "validation_errors"
    ]

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(validated_records)

    print("Valid records:", valid_count)
    print("Invalid records:", invalid_count)
    print("\nValidated output saved to:", OUTPUT_FILE)

    # Validation test cases
    print("\nVALIDATION TEST CASES")
    print("---------------------")

    # T01: Normal input
    test01 = records[0].copy()

    # T02: Missing input
    test02 = records[0].copy()
    test02["value"] = ""

    # T03: Constraint violation
    test03 = records[0].copy()
    test03["value"] = "-10"

    test_cases = [
        ("T01 - Normal Input", test01, False),
        ("T02 - Missing Input", test02, True),
        ("T03 - Negative Value", test03, True)
    ]

    for name, data, should_fail in test_cases:

        errors = validate_record(data)

        expected = "Reject" if should_fail else "Accept"
        observed = "Reject" if errors else "Accept"

        result = "PASS" if bool(errors) == should_fail else "FAIL"

        print("\n", name)
        print("Expected:", expected)
        print("Observed:", observed)
        print("Result:", result)

        if errors:
            print("Reason:", ", ".join(errors))


if __name__ == "__main__":
    main()
