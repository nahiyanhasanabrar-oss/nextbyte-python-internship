# Week 6: Data Processing (CSV Cleaning & Summary)

## Overview
This task covers the CSV data processing track for the NextByte Studio Python Programming Internship. It generates a demo dataset (`raw_orders.csv`), cleans duplicate and invalid/missing numeric entries, excludes cancelled orders from revenue calculations, exports `cleaned_orders.csv`, and writes a category-wise summary to `summary.txt`.

## What `week6.py` Does
- **Demo Dataset Creation (`write_demo_dataset`):** Creates sample order records including duplicates, missing/invalid amounts, and a cancelled order.
- **Cleaning & Validation (`clean_and_summarize`):** Removes duplicate order IDs, skips missing/negative/non-numeric amounts, keeps valid records in `cleaned_orders.csv`, and aggregates completed revenue by category.
- **Reporting:** Prints the summary in the terminal and saves it to `week6_output/summary.txt`.

## How to Run
```bash
python3 week6.py


Output Files

    week6_output/raw_orders.csv

    week6_output/cleaned_orders.csv

    week6_output/summary.txt

Notes & Security

    No API keys, credentials, or private user data are included in this repository.

Author

MD Robiul Islam Nahiyan 

GitHub: @nahiyanhasanabrar-oss
