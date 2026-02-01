# Email & Phone Auto Cleaner (Python)

## Problem
Clients often send customer lists in messy formats:
- Emails in UPPERCASE / mixed case
- Phone numbers in different formats
- Empty rows
- Duplicate records

## Solution
This Python tool cleans the data in one click and creates a CRM-ready Excel file.

## Features
- Convert all emails to lowercase
- Keep only digits in phone numbers
- Remove empty rows
- Remove duplicate rows
- Save clean Excel file

## Project Structure
email_phone_cleaner/
│
├── data/
│   ├── raw_customers.xlsx
│   └── clean_customers.xlsx
│
├── src/
│   ├── read_file.py
│   ├── clean_email.py
│   ├── clean_phone.py
│   ├── remove_invalid.py
│   ├── remove_duplicates.py
│   └── save_file.py
│
└── main.py

## How to Run

1. Install requirements
`bash
pip install pandas openpyxl