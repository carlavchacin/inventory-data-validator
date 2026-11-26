# Inventory Data Validator

A lightweight Python utility to validate CSV inventory exports, flag missing or duplicate SKU entries, and summarize stock discrepancies.

## Features
- Checks for empty required fields and duplicate item IDs
- Highlights low-stock or mismatched count rows
- Outputs a clean summary for quick review

## Usage
```bash
python validate_inventory.py sample_inventory.csv
