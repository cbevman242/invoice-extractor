from pathlib import Path
import pandas as pd


def create_invoice_data():
    """Return a list of sample invoices."""

    return [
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


def create_report(df):
    """Print a business summary."""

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


def export_csv(df):
    """Save invoices to a CSV file."""

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "invoices.csv"

    df.to_csv(output_file, index=False)

    print(f"\nSuccessfully exported {len(df)} invoices to {output_file}")


def show_high_value_invoices(df, threshold):
    """Show invoices greater than or equal to a chosen amount."""

    high_value = df[df["Total"] >= threshold]

    print("\nHIGH VALUE INVOICES")
    print("=" * 40)
    print(f"Threshold: ${threshold:.2f}")

    if high_value.empty:
        print("No high-value invoices found.")
    else:
        print(high_value[["Vendor", "Invoice Number", "Total", "Status"]])


def show_sorted_invoices(df):
    """Display invoices from highest to lowest value."""

    sorted_df = df.sort_values(by="Total", ascending=False)

    print("\nINVOICES SORTED BY VALUE")
    print("=" * 40)

    print(sorted_df[["Vendor", "Invoice Number", "Total", "Status"]])


def main():
    invoices = create_invoice_data()
    df = pd.DataFrame(invoices)

    create_report(df)

    threshold = float(input("\nEnter high-value invoice threshold: $"))
    show_high_value_invoices(df, threshold)

    show_sorted_invoices(df)

    export_csv(df)


if __name__ == "__main__":
    main()