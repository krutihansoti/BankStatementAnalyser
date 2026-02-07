import pandas as pd
from dateutil import parser as date_parser


def categorize_transaction(description, amount):
    desc = description.lower()

    if amount > 0:
        return "Income"
    if "swiggy" in desc or "zomato" in desc:
        return "Food"
    if "uber" in desc or "ola" in desc:
        return "Travel"
    if "electricity" in desc or "bill" in desc:
        return "Bills"
    if "amazon" in desc or "flipkart" in desc:
        return "Shopping"

    return "Other"


def normalize_bank_csv(file):
    raw_df = pd.read_csv(file, header=None)

    header_row_index = None

    for i, row in raw_df.iterrows():
        row_values = row.astype(str).str.lower().tolist()
        if "date" in row_values:
            header_row_index = i
            break

    if header_row_index is None:
        raise ValueError("Could not find transaction table header")

    file.seek(0)
    df = pd.read_csv(file, header=header_row_index)

    df.columns = [c.strip().lower() for c in df.columns]

    rows = []

    for _, row in df.iterrows():
        date_val = row.get("date")
        desc_val = row.get("description") or row.get("detail")

        if pd.isna(date_val) or pd.isna(desc_val):
            continue

        date = date_parser.parse(str(date_val), dayfirst=True).date().isoformat()
        description = str(desc_val).lower().strip()

        if "amount" in df.columns and pd.notna(row.get("amount")):
            amount = float(row.get("amount"))
        elif pd.notna(row.get("paid in")):
            amount = float(row.get("paid in"))
        elif pd.notna(row.get("paid out")):
            amount = -float(row.get("paid out"))
        else:
            continue

        category = categorize_transaction(description, amount)

        rows.append({
            "date": date,
            "description": description,
            "amount": amount,
            "category": category
        })

    return pd.DataFrame(rows)
