import csv
import sys
import math
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Default input file
DEFAULT_INPUT = BASE_DIR / "Input" / "practice-data.csv"


def process_record(row):
    """Process one simulated sensor reading."""

    required_fields = [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]

    # Check missing fields
    for field in required_fields:
        if field not in row or not str(row[field]).strip():
            return "INVALID", f"Missing field: {field}"

    try:
        value = float(row["value"])
        threshold = float(row["threshold"])

    except (ValueError, TypeError):
        return "INVALID", "Value or threshold is not numeric"

    # Check finite and non-negative values
    if not math.isfinite(value) or not math.isfinite(threshold):
        return "INVALID", "Value or threshold is not finite"

    if value < 0 or threshold < 0:
        return "INVALID", "Negative value or threshold"

    # Threshold state logic
    if value > threshold:
        return "ALERT", "Threshold exceeded"

    return "NORMAL", "Reading within threshold"


def simulate_firmware(input_file):
    input_file = Path(input_file)

    if not input_file.is_absolute():
        input_file = BASE_DIR / input_file

    output_file = (
        BASE_DIR / "Output" /
        f"{input_file.stem}-simulated-output.csv"
    )

    if not input_file.exists():
        print("ERROR: Input file not found.")
        return

    results = []

    with open(input_file, "r", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            print("ERROR: Input CSV is empty or has no header.")
            return

        required_fields = {
            "sample_id", "timestamp", "sensor",
            "value", "threshold", "status"
        }

        if not required_fields.issubset(set(reader.fieldnames)):
            print("ERROR: Required columns are missing.")
            return

        for row in reader:
            state, message = process_record(row)

            row["simulated_state"] = state
            row["message"] = message

            results.append(row)

    # Save output
    output_file.parent.mkdir(parents=True, exist_ok=True)

    output_fields = reader.fieldnames + [
        "simulated_state", "message"
    ]

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(results)

    print("Firmware simulation completed!")
    print("Total records processed:", len(results))
    print("Output saved to:", output_file.name)


if __name__ == "__main__":
    input_path = (
        sys.argv[1] if len(sys.argv) > 1
        else DEFAULT_INPUT
    )

    simulate_firmware(input_path)
