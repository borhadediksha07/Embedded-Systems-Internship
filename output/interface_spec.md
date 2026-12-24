# EMBEDDED SYSTEMS INTERNSHIP
## Task 01: Define Interfaces

### 1. Project Overview

Project Name: Simulated Sensor Monitor

Task: Define Interfaces

Organization: Swynex Technologies

### 2. Objective

To define virtual sensor interfaces, specify
data types and units, and validate sensor data.

### 3. Input Files

1. practice-data.csv
2. data-dictionary.csv
3. validation-template.csv

### 4. Input Fields

- sample_id
- timestamp
- sensor
- value
- threshold
- status

### 5. Sensor Interface Details

The simulated project contains three virtual sensors.

| Sensor      | Proposed Unit | Data Type |
| Temperature | °C            | Numeric |
| Voltage     | V             | Numeric |
| Current     | A             | Numeric |



### 6. Data Interface Fields

| Field     |  Data Type   |   Description |
|
| sample_id | String       |  Unique sample identifier |
| timestamp | ISO DateTime | UTC timestamp |
| sensor    | String       | Sensor name |
| value     | Numeric      | Sensor reading |
| threshold | Numeric      | Reference threshold |
| status    | String       | Record status |

### 7. Input Assumptions

1. Sensor names are temperature, voltage
   and current.
2. Numeric readings must be non-negative.
3. Timestamp follows ISO 8601 format.
4. Missing required fields are not accepted.
5. Original input data must remain unchanged.

### 8. Validation

Three validation cases will be performed:

1. Normal input case
2. Missing input case
3. Invalid input case

### 9. Tools Used

- Visual Studio Code
- Python
- CSV files

### 10. Output

Interface Specification and
Validation Report.