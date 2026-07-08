from pathlib import Path
import pandas as pd
#
# Create output folder
#
output_folder = Path("output")
output_folder.mkdir(exist_ok=True)
#
# Multiple invoices
#
invoices = [
    {
        "Vendor": "ABC Supplies",
        "Invoice Number": "INV-1045",
        "Date": "2026-07-08",
        "Total": 523.40,
        "Status": "Pending"
    },
    {
        "Vendor": "Office Depot",
        "Invoice Number": "INV-1046",
        "Date": "2026-07-09",
        "Total": 129.99,
        "Status": "Paid"
    },
    {
        "Vendor": "Staples",
        "Invoice Number": "INV-1047",
        "Date": "2026-07-10",
        "Total": 853.22,
        "Status": "Pending"
    },
    {
        "Vendor": "Glow",
        "Invoice Number": "INV-1048",
        "Date": "2026-07-08",
        "Total": 1023.54,
        "Status": "Pending"
    },
    {
        "Vendor": "Glow",
        "Invoice Number": "INV-1049",
        "Date": "2026-07-09",
        "Total": 268.95,
        "Status": "Pending"
    }
]
#
# Convert to DataFrame
#
df = pd.DataFrame(invoices)
#
# Calculate the total value of all invoices
#
total_amount = df["Total"].sum()
average_amount = df["Total"].mean()
highest_invoice = df["Total"].max()
lowest_invoice = df["Total"].min()

pending_count = len(df[df["Status"] == "Pending"])
paid_count = len(df[df["Status"] == "Paid"])

print("=" * 40)
print("INVOICE REPORT")
print("=" * 40)

print(f"Total invoices : {len(df)}")
print(f"Total value    : ${total_amount:.2f}")
print(f"Average value  : ${average_amount:.2f}")
print(f"Largest invoice: ${highest_invoice:.2f}")
print(f"Smallest invoice: ${lowest_invoice:.2f}")
print(f"Pending        : {pending_count}")
print(f"Paid           : {paid_count}")
#
# Save to CSV
#
output_file = output_folder / "invoices.csv"
df.to_csv(output_file, index=False)

print(f"Successfully exported {len(invoices)} invoices to {output_file}")