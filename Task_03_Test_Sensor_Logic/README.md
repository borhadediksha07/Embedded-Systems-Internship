# Task 03 – Test Sensor Logic

## Objective
To test sensor logic by identifying missing inputs and out-of-range sensor values.

## Input Files
- practice-data.csv
- mock-input.json
- data-dictionary.csv
- validation-template.csv

## Tools Used
- Python
- Visual Studio Code
- CSV and JSON files

## Test Cases

1. T01 – Normal input validation.
2. T02 – Missing or empty input validation.
3. T03 – Constraint violation validation.

## Assumption
A sensor value greater than its supplied threshold is treated as an out-of-range value. A synthetic record was created to test missing sensor input.

## Output
The program generates test-results.csv containing expected results, observed results, validation status and evidence.

## Limitations
The test uses fictional practice data. The threshold comparison is based on the supplied threshold and does not represent actual sensor operating limits.

## Full Dataset Validation

The original practice dataset contains 24 sensor records.

The Python program checks:
- Missing or empty required fields.
- Sensor values greater than their supplied thresholds.

The program also tests three individual validation cases:
- T01: Normal input.
- T02: Missing sensor input (synthetic example).
- T03: Out-of-range sensor input.

## Conclusion

The test program was executed successfully. The generated test-results.csv contains the expected, observed and pass/fail results for all three test cases.

The full dataset validation provides additional checks for missing data and threshold violations.
