# Guru99 Bank Automation Testing Framework

## 1. Project Overview

This project automates the Guru99 Bank application using Python, Selenium WebDriver and Pytest.

The framework follows the **Page Object Model (POM)** design pattern to maintain reusable, readable and maintainable automation scripts. It covers five test cases related to login page validation, successful login and manager home page validation.

## 2. Technologies Used

- **Programming Language:** Python
- **Automation Tool:** Selenium WebDriver
- **Testing Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Excel Integration:** OpenPyXL
- **Configuration Management:** ConfigParser
- **Browsers Supported:** Google Chrome and Microsoft Edge

## 3. Project Structure

```text
Guru99BankAutomation_Python/
├── config/
│   └── config.ini
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── home_page.py
├── tests/
│   ├── conftest.py
│   ├── test_login_page.py
│   └── test_bank_login.py
├── utils/
│   ├── config_reader.py
│   ├── driver_factory.py
│   └── excel_reader.py
├── test_data/
│   ├── TestData.xlsx
│   └── README.txt
├── requirements.txt
├── pytest.ini
└── README.md
```

## 4. Test Cases Implemented

| Test Case | Description |
|---|---|
| TC-1 | Validate the login page title |
| TC-2 | Validate UserID, Password, LOGIN and RESET elements |
| TC-3 | Perform successful login using Excel test data |
| TC-4 | Validate the Manager home page title |
| TC-5 | Validate Manager and New Customer links |

## 5. Test Data Generation

**Application URL:** https://demo.guru99.com/V4/

1. Open the Guru99 Bank demo website.
2. Scroll down to the **Steps To Generate Access** section.
3. Click the credential-generation link provided there.
4. Enter your email address and submit.
5. Note the generated UserID and Password.

### Update Excel Test Data

Open `test_data/TestData.xlsx`, worksheet `Credentials`. Replace the placeholder values in row 2 under the `UserID` and `Password` columns with your generated credentials, then save the workbook.

The automation framework reads these credentials using OpenPyXL. Do not hardcode credentials in Python files or share your completed workbook.

## 6. Configuration Management

All environment-specific details are maintained in `config/config.ini`, including:

- Application URL
- Browser selection
- Expected login page title
- Expected home page title
- Explicit wait duration
- Excel file location and worksheet name

## 7. Installation and Setup

### Prerequisites

- Python 3.9 or later
- Google Chrome or Microsoft Edge
- Visual Studio Code or PyCharm
- Internet connection

### Step 1: Extract and open the project

Extract the ZIP file and open the project folder in VS Code or another Python IDE.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate it (Windows)

```bash
.venv\\Scripts\\activate
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 8. Execution Instructions

Run all test cases:

```bash
python -m pytest
```

Run using Chrome:

```bash
python -m pytest --browser=chrome
```

Run using Edge:

```bash
python -m pytest --browser=edge
```

Run only login page tests:

```bash
python -m pytest tests/test_login_page.py
```

Run only bank login tests:

```bash
python -m pytest tests/test_bank_login.py
```

## 9. Framework Components

- **Base Page:** Common Selenium operations and explicit wait functionality.
- **Login Page:** Login page elements, form validation and authentication.
- **Home Page:** Manager and New Customer link validation.
- **Driver Factory:** Initializes Chrome or Edge WebDriver.
- **Config Reader:** Reads application and browser configuration.
- **Excel Reader:** Reads login credentials from the external Excel workbook.
- **Pytest Fixtures:** Manage browser initialization and closure.

## 10. Expected Results

- TC-1 validates the login page title.
- TC-2 validates the login page elements.
- TC-3 validates successful authentication.
- TC-4 validates the manager home page title.
- TC-5 validates the required home page links.

Pytest displays the execution status of each test case in the terminal.

## 11. Important Notes

- Generate valid Guru99 credentials before running TC-3, TC-4 and TC-5.
- Do not hardcode credentials in Python files.
- Keep the Excel test data file updated.
- Ensure the selected browser is installed.
- Selenium Manager normally handles browser driver management in supported environments.
- The Guru99 demo website must be accessible during execution.

## 12. Conclusion

This project demonstrates web application automation using Python, Selenium WebDriver and Pytest. It implements the Page Object Model, Excel-based test data management, reusable browser configuration and automated validation of five Guru99 Bank test cases.
