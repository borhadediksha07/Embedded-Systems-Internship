# Embedded Systems Internship

## Task 01 – Define Interfaces

**Organization:** Swynex Technologies  
**Project:** Simulated Sensor Monitor

### 1. Project Overview

The objective of this project is to define virtual sensor interfaces, specify their data types and measurement units, and validate the supplied sensor data.

### 2. Software and Tools Used

- Visual Studio Code
- Python 3.15
- Microsoft Excel
- CSV files

### 3. Input Files

1. practice-data.csv
2. data-dictionary.csv
3. validation-template.csv

### 4. Virtual Sensor Interfaces

The project contains three virtual sensors:

| Sensor      | Proposed Unit | Data Type |

| Temperature | °C            | Numeric |
| Voltage     | V             | Numeric |
| Current     | A             | Numeric |



### 5. Data Validation

A Python program was developed to validate the supplied sensor records.

The program checks:

- Missing input fields.
- Valid sensor names.
- Numeric sensor readings and thresholds.
- Non-negative numeric values.
- Timestamp format.
- Valid status values.

### 6. Validation Test Cases

| Test ID | Test Case             | Expected Result |

| T01     | Normal input          | Accept |
| T02     | Missing input         | Reject |
| T03     | Negative sensor value | Reject |

All three test cases passed during program execution.

### 7. Input-to-Output Workflow

1. Read the original practice-data.csv file.
2. Identify sensor fields and data types.
3. Define virtual sensor interfaces and proposed units.
4. Develop the Python validation program.
5. Execute validation test cases.
6. Record results in validation-results.csv.
7. Save screenshots as validation evidence.

### 8. Project Files

- interface_spec.md – Interface specification.
- validate.py – Python validation program.
- validation-results.csv – Validation test results.
- README.md – Project documentation.

### 9. Assumptions and Limitations

- The project uses fictional practice data.
- Sensor units are proposed assumptions.
- Negative sensor values are rejected under the documented validation rule.
- Threshold comparison and physical sensor operation are not implemented.
- No physical hardware or real-time sensor connection is used.

### 10. How to Run the Program

Open the project folder in VS Code and execute:

```bash
python Output/validate.py
```

The program reads the original CSV file from the Input folder and displays the validation results in the terminal.

### 11. Conclusion

The project successfully demonstrates virtual sensor interface definition, data validation, test-case execution, and documentation using Python and CSV files.