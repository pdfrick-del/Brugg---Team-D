from datetime import date
from pathlib import Path

CSV_PATH_FEES = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "Library_User_Fees_data.csv"
)
ANNUAL_FEE = 50


def update_membership_fees(fees):
    """Return whether a new annual fee is due for this account."""
    today = date.today()
    registration_date = date.fromisoformat(fees["Account_Creation_Date"])
    last_update = date.fromisoformat(fees["Last_Update"])

    annual_date = date(today.year, registration_date.month, 1)

    return last_update < annual_date <= today


def calculate_discount(registration_date):
    """Calculate the membership discount based on account age."""
    today = date.today()
    years = today.year - registration_date.year

    if (today.month, today.day) < (
        registration_date.month,
        registration_date.day,
    ):
        years -= 1

    if years >= 10:
        return 10

    elif years >= 5:
        return 5

    return 0


def calculating_annual_fee(registration_date):
    """Return the annual fee after applying the account discount."""
    annual_fee = ANNUAL_FEE - calculate_discount(registration_date)
    return annual_fee


def adding_current_annual_fee(outstanding_amount, annual_fee):
    """Add the annual fee to the outstanding balance."""
    outstanding_amount = outstanding_amount + annual_fee
    return outstanding_amount


def late_fee(outstanding_amount, annual_fee):
    """Calculate the late fee on the balance excluding this year's fee."""
    late_fee = (outstanding_amount - annual_fee) * 0.1
    return late_fee


def adding_current_late_fee(outstanding_amount, late_fee):
    """Add the late fee to the outstanding balance."""
    outstanding_amount = outstanding_amount + late_fee
    return outstanding_amount
