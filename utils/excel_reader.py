"""Read the single valid login credential from the external Excel workbook."""
from pathlib import Path
from openpyxl import load_workbook
from utils.config_reader import PROJECT_ROOT, get_config


def read_credentials():
    """
    Static utility-style function used by the login tests.
    Reads exactly one credential row from TestData.xlsx.
    Expected headers: UserID and Password.
    """
    excel_path = PROJECT_ROOT / get_config("test_data", "excel_file")
    sheet_name = get_config("test_data", "sheet_name")

    if not excel_path.exists():
        raise FileNotFoundError(f"Test data workbook not found: {excel_path}")

    workbook = load_workbook(excel_path, data_only=True, read_only=True)
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(f"Worksheet '{sheet_name}' not found in {excel_path.name}")

        sheet = workbook[sheet_name]
        rows = sheet.iter_rows(values_only=True)
        headers = next(rows, None)
        if not headers:
            raise ValueError("Excel worksheet is empty.")

        normalized_headers = {
            str(value).strip().lower(): index
            for index, value in enumerate(headers)
            if value is not None
        }
        if "userid" not in normalized_headers or "password" not in normalized_headers:
            raise ValueError("Excel must contain 'UserID' and 'Password' column headers.")

        credential_row = next(rows, None)
        if not credential_row:
            raise ValueError("Excel must contain one credential row below the headers.")

        user_id = credential_row[normalized_headers["userid"]]
        password = credential_row[normalized_headers["password"]]
        user_id = "" if user_id is None else str(user_id).strip()
        password = "" if password is None else str(password).strip()

        placeholders = {"ENTER_USER_ID", "ENTER_PASSWORD"}
        if not user_id or not password or user_id in placeholders or password in placeholders:
            raise ValueError(
                "Enter the one valid Guru99 UserID and Password in "
                "test_data/TestData.xlsx before running TC-3, TC-4 and TC-5."
            )
        return user_id, password
    finally:
        workbook.close()
