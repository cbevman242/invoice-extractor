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

